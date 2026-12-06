#!/usr/bin/env python3
"""Build and inspect one portable 3XMR ZIP. This does not assert review readiness."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import struct
import zipfile


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "3xmr"
CATEGORIES = {
    "Business & Operations", "Communication", "Creativity", "Data & Analytics",
    "Developer Tools", "Education & Research", "Entertainment", "Finance",
    "Healthcare", "Other", "Productivity", "Scientific Research", "Security", "Travel",
}
FILES = (
    "plugin.json", "mcp.json", ".claude-plugin/plugin.json", ".mcp.json",
    "skills/3xmr-research/SKILL.md", "assets/logo.png", "assets/icon.png",
)
REGISTRY_SCHEMA = "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(files):
    manifests = {name: json.loads(data) for name, data in files.items() if name.endswith(".json")}
    manifest = manifests["plugin.json"]
    require(manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "portable schema")
    require(manifest["name"] == "3xmr", "preserve source plugin identity")
    require(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]), "semantic version")
    require(isinstance(manifest["description"], str) and len(manifest["description"]) == 136, "directory summary must be 136 characters")
    require(not any(k in manifest for k in ("apps", "skills", "mcpServers", "interface")), "portable top-level declarations")
    for name, item in manifests.items():
        require(item.get("apps") is None, f"public upload app binding: {name}")
        require(item.get("extensions", {}).get("com.openai", {}).get("apps") is None, f"nested public app binding: {name}")
    compat = manifests[".claude-plugin/plugin.json"]
    for key in ("name", "version", "description", "author", "homepage", "repository"):
        require(manifest[key] == compat[key], f"compatibility mismatch: {key}")
    endpoint = "https://toolbox.3xmr.com/mcp"
    require(manifests["mcp.json"]["$schema"] == "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", "MCP schema")
    for name, transport in (("mcp.json", "streamable-http"), (".mcp.json", "http")):
        servers = manifests[name]["mcpServers"]
        require(set(servers) == {"3xmr"}, f"unexpected server: {name}")
        require(servers["3xmr"] == {"type": transport, "url": endpoint}, f"MCP config changed: {name}")
    openai = manifest["extensions"]["com.openai"]
    interface = openai["interface"]
    for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
        value = interface[field]
        require(isinstance(value, str) and 0 < len(value) <= limit, f"listing length: {field}")
    require(interface["category"] in CATEGORIES, "unsupported category")
    prompts = interface["defaultPrompt"]
    require(isinstance(prompts, list) and 1 <= len(prompts) <= 3, "default prompt count")
    require(all(isinstance(p, str) and p.strip() and len(p) <= 128 and "\n" not in p and "@" not in p for p in prompts), "default prompts")
    require(len({" ".join(p.split()) for p in prompts}) == len(prompts), "duplicate default prompts")
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        if key in interface:
            require(interface[key].startswith("https://") and len(interface[key]) <= 1024 and "@" not in interface[key], f"URL syntax: {key}")
    icons = {}
    for key, minimum in (("logo", 256), ("composerIcon", 48)):
        name = interface[key].removeprefix("./")
        require(name in files, f"missing icon: {key}")
        data = files[name]
        require(data[:8] == b"\x89PNG\r\n\x1a\n", f"not PNG: {name}")
        width, height = struct.unpack(">II", data[16:24])
        require(minimum <= width <= 4096 and height == width and len(data) <= 5 * 1024 * 1024, f"icon dimensions/size: {name}")
        icons[name] = {"width": width, "height": height, "bytes": len(data)}
    cases = openai["review"]["test_cases"]
    require(len(cases["positive"]) == 5 and len(cases["negative"]) == 3, "review case counts")
    for kind, required in (("positive", ("description", "prompt", "tools_triggered", "expected_behavior")), ("negative", ("description", "prompt"))):
        for case in cases[kind]:
            require(all(isinstance(case.get(k), str) and case[k].strip() for k in required), f"review case fields: {kind}")
    require(openai["publication"]["release_notes"].strip(), "release notes")
    skill = files["skills/3xmr-research/SKILL.md"].decode()
    require(skill.startswith("---\nname: 3xmr-research\n") and "\ndescription: " in skill.split("---", 2)[1], "skill frontmatter")
    for name, data in files.items():
        if not name.endswith(".png"):
            text = data.decode("utf-8")
            require(not re.search(r"qma_[A-Za-z0-9_-]{24,}|-----BEGIN .*PRIVATE KEY-----", text), f"credential-shaped content: {name}")
            require(not re.search(r"0[xX][0-9a-fA-F]{40}", text), f"wallet-shaped content: {name}")
            require(not re.search(r"https?://(?:localhost|127\.0\.0\.1|10\.10\.)", text), f"private endpoint: {name}")
    return {"name": manifest["name"], "version": manifest["version"], "icons": icons, "subtitle_characters": len(interface["shortDescription"]), "positive_cases": 5, "negative_cases": 3}


def validate_repository(root, manifest, mcp):
    """Check discovery metadata against the plugin that will be packaged."""
    codex = load_json(root / ".agents/plugins/marketplace.json")
    claude = load_json(root / ".claude-plugin/marketplace.json")
    interface = manifest["extensions"]["com.openai"]["interface"]
    require(len(codex["plugins"]) == len(claude["plugins"]) == 1, "unexpected listed plugin")
    for marketplace in (codex, claude):
        entry = marketplace["plugins"][0]
        require(entry["name"] == manifest["name"], "marketplace plugin name")
        require(entry["version"] == manifest["version"], "marketplace plugin version")
    require(codex["plugins"][0]["source"] == {"source": "local", "path": "./plugins/3xmr"}, "Codex marketplace source")
    require(claude["plugins"][0]["source"] == "./plugins/3xmr", "Claude marketplace source")
    require(codex["interface"]["displayName"] == interface["displayName"], "marketplace display name")
    require(codex["plugins"][0]["category"] == interface["category"], "marketplace category")
    require(claude["owner"] == manifest["author"] and claude["plugins"][0]["description"] == manifest["description"], "Claude marketplace metadata")
    server = load_json(root / "server.json")
    require(server["$schema"] == REGISTRY_SCHEMA, "registry schema")
    require(server["name"] == "com.3xmr/research", "registry namespace")
    require(server["version"] == manifest["version"], "registry version")
    for field in ("title", "description"):
        value = server[field]
        require(isinstance(value, str) and value.strip() and len(value) <= 100, f"registry length: {field}")
    require(server["title"] == interface["displayName"], "registry title")
    require(server["repository"] == {"url": manifest["repository"], "source": "github"}, "registry repository")
    require(server["websiteUrl"] == manifest["homepage"], "registry website")
    require(server["remotes"] == [mcp["mcpServers"][manifest["name"]]], "registry remote")
    require(not server.get("packages"), "registry is remote-only")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    require(PLUGIN not in output.parents, "archive must be outside plugin")
    files = {}
    for name in FILES:
        file = PLUGIN / name
        require(file.is_file() and not file.is_symlink(), f"missing or linked file: {name}")
        require(file.resolve().is_relative_to(PLUGIN.resolve()), f"linked parent: {name}")
        files[name] = file.read_bytes()
    result = validate(files)
    manifest = json.loads(files["plugin.json"])
    validate_repository(ROOT, manifest, json.loads(files["mcp.json"]))
    output.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation protects prior packages. Stable timestamps/order make
    # the identical reviewed bytes produce the identical archive.
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(f"3xmr/{name}", date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    with zipfile.ZipFile(output) as archive:
        require(archive.testzip() is None, "archive CRC check")
        require(set(archive.namelist()) == {f"3xmr/{n}" for n in FILES}, "unexpected archive entries")
        unpacked = {}
        for item in archive.infolist():
            require(not PurePosixPath(item.filename).is_absolute() and ".." not in PurePosixPath(item.filename).parts, "unsafe archive path")
            name = item.filename.removeprefix("3xmr/")
            unpacked[name] = archive.read(item)
            require(unpacked[name] == files[name], f"archived byte mismatch: {name}")
        validate(unpacked)
    result.update(archive=str(output), sha256=hashlib.sha256(output.read_bytes()).hexdigest(), bytes=output.stat().st_size, files=list(sorted(files)), structural_validation="passed", submission_ready=False, readiness_note="Review docs/DIRECTORY_SUBMISSION.md and current evidence. Packaging does not establish policy, authentication, demo or portal readiness.")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
