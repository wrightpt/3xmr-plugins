"""Offline schema, discovery parity, and archive regression checks."""

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

from jsonschema import Draft7Validator, FormatChecker, ValidationError


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("directory_package", ROOT / "scripts/build-directory-package.py")
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)
MARKETPLACES = (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


class DirectoryBundleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plugin = read_json(ROOT / "plugins/3xmr/plugin.json")
        cls.mcp = read_json(ROOT / "plugins/3xmr/mcp.json")
        cls.server = read_json(ROOT / "server.json")
        cls.schema = read_json(ROOT / "tests/schemas/server-2025-12-11.schema.json")
        cls.validator = Draft7Validator(cls.schema, format_checker=FormatChecker())
        cls.files = {name: (ROOT / "plugins/3xmr" / name).read_bytes() for name in BUILDER.FILES}

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repository"
        self.root.mkdir()
        for directory in ("plugins", "scripts", ".agents", ".claude-plugin"):
            shutil.copytree(ROOT / directory, self.root / directory, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copyfile(ROOT / "server.json", self.root / "server.json")

    def write_json(self, relative, value):
        (self.root / relative).write_text(json.dumps(value), encoding="utf-8")

    def build(self, output):
        return subprocess.run(
            [sys.executable, "-B", str(self.root / "scripts/build-directory-package.py"), "--output", str(output)],
            text=True, capture_output=True, check=False,
        )

    def test_registry_schema_and_source_metadata(self):
        Draft7Validator.check_schema(self.schema)
        self.assertEqual(self.server["$schema"], self.schema["$id"])
        self.validator.validate(self.server)
        self.assertEqual(self.server["name"], "com.3xmr/research")
        self.assertEqual(self.server["title"], self.plugin["extensions"]["com.openai"]["interface"]["displayName"])
        self.assertEqual(self.server["repository"], {"url": self.plugin["repository"], "source": "github"})
        self.assertEqual(self.server["websiteUrl"], self.plugin["homepage"])
        self.assertEqual(self.server["remotes"], [self.mcp["mcpServers"]["3xmr"]])
        self.assertEqual(self.server["remotes"][0]["url"], "https://toolbox.3xmr.com/mcp")
        self.assertNotIn("packages", self.server)

    def test_all_release_versions_are_0_2_2(self):
        versions = [self.plugin["version"], self.server["version"]]
        versions.append(read_json(ROOT / "plugins/3xmr/.claude-plugin/plugin.json")["version"])
        versions.extend(read_json(ROOT / path)["plugins"][0]["version"] for path in MARKETPLACES)
        self.assertEqual(versions, ["0.2.2"] * 5)
        BUILDER.validate_repository(ROOT, self.plugin, self.mcp)

    def test_registry_character_limits(self):
        for field in ("title", "description"):
            with self.subTest(field=field):
                self.assertLessEqual(len(self.server[field]), 100)
                self.assertGreater(len(self.server[field]), 0)
                boundary = copy.deepcopy(self.server)
                boundary[field] = "é" * 100  # Characters, not UTF-8 byte length.
                self.validator.validate(boundary)
                for invalid in ("", "é" * 101):
                    boundary[field] = invalid
                    with self.assertRaises(ValidationError):
                        self.validator.validate(boundary)

    def test_directory_summary_length_and_wallet_safety(self):
        self.assertEqual(len(self.plugin["description"]), 136)
        for length in (135, 137):
            candidate = copy.deepcopy(self.plugin)
            candidate["description"] = "x" * length
            files = dict(self.files, **{"plugin.json": json.dumps(candidate).encode()})
            with self.assertRaisesRegex(ValueError, "directory summary"):
                BUILDER.validate(files)
        for name, data in self.files.items():
            if name.endswith(".png"):
                continue
            for prefix in ("0x", "0X"):
                with self.subTest(file=name, prefix=prefix):
                    wallet = prefix + "1" * 40
                    if name.endswith(".json"):
                        value = json.loads(data)
                        value["wallet_canary"] = wallet
                        payload = json.dumps(value).encode()
                    else:
                        payload = data + ("\n" + wallet).encode()
                    files = dict(self.files, **{name: payload})
                    with self.assertRaisesRegex(ValueError, "wallet-shaped content"):
                        BUILDER.validate(files)

    def test_review_cases_use_recorded_catalog(self):
        deployed = read_json(ROOT / "tests/fixtures/deployed-gateway-20261206.json")
        tools = set(deployed["toolNames"])
        self.assertEqual(len(tools), 15)
        cases = self.plugin["extensions"]["com.openai"]["review"]["test_cases"]["positive"]
        for case in cases:
            with self.subTest(case=case["description"][:3]):
                self.assertLessEqual({t.strip() for t in case["tools_triggered"].split(",")}, tools)
        self.assertEqual(deployed["threadUi"], {"entrypoints": [{"type": "thread"}]})
        self.assertEqual(deployed["resourceUi"]["preferredDisplayMode"], "inline")
        successes = [c for c in deployed["freeAuditChecks"] if c.get("isError") is False]
        self.assertEqual(len(successes), 2)
        self.assertTrue(all(0 < c["window_seconds"] <= 72 * 3600 for c in successes))
        fallback = next(c for c in deployed["executedFallbacks"] if c["tool"] == "audit_trader_fills")
        self.assertEqual(fallback["effective_window_seconds"], 3600)
        self.assertTrue(fallback["source_bound_disclosed"])

    def test_schema_rejects_invalid_namespace_transport_and_repository(self):
        for field, invalid in (
            ("name", "com.3xmr/research/extra"),
            ("remotes", [{"type": "http", "url": "https://toolbox.3xmr.com/mcp"}]),
            ("remotes", [{"type": "streamable-http", "url": "not-a-url"}]),
            ("repository", {"source": "github", "url": 42}),
        ):
            with self.subTest(field=field, invalid=invalid):
                candidate = copy.deepcopy(self.server)
                candidate[field] = invalid
                with self.assertRaises(ValidationError):
                    self.validator.validate(candidate)

    def test_builder_rejects_registry_drift(self):
        for field, invalid, message in (
            ("$schema", "https://example.com/schema.json", "registry schema"),
            ("name", "com.3xmr/other", "registry namespace"),
            ("version", "0.2.0", "registry version"),
            ("title", "Other title", "registry title"),
            ("title", "x" * 101, "registry length: title"),
            ("description", "x" * 101, "registry length: description"),
            ("description", " ", "registry length: description"),
            ("repository", {"url": "https://github.com/example/other", "source": "github"}, "registry repository"),
            ("websiteUrl", "https://example.com", "registry website"),
            ("remotes", [{"type": "streamable-http", "url": "https://example.com/mcp"}], "registry remote"),
            ("packages", [{"identifier": "unexpected"}], "registry is remote-only"),
        ):
            with self.subTest(field=field, invalid=invalid):
                candidate = copy.deepcopy(self.server)
                candidate[field] = invalid
                self.write_json("server.json", candidate)
                with self.assertRaisesRegex(ValueError, message):
                    BUILDER.validate_repository(self.root, self.plugin, self.mcp)

    def test_builder_rejects_marketplace_version_and_source_drift(self):
        for path in MARKETPLACES:
            original = read_json(self.root / path)
            for field, invalid, message in (
                ("version", "0.2.0", "marketplace plugin version"),
                ("name", "other", "marketplace plugin name"),
                ("source", "../other", "marketplace source"),
            ):
                with self.subTest(path=path, field=field):
                    candidate = copy.deepcopy(original)
                    candidate["plugins"][0][field] = invalid
                    self.write_json(path, candidate)
                    with self.assertRaisesRegex(ValueError, message):
                        BUILDER.validate_repository(self.root, self.plugin, self.mcp)
            self.write_json(path, original)

    def test_builder_rejects_empty_or_duplicate_marketplace_entries(self):
        for path in MARKETPLACES:
            original = read_json(self.root / path)
            for entries in ([], original["plugins"] * 2):
                with self.subTest(path=path, count=len(entries)):
                    candidate = copy.deepcopy(original)
                    candidate["plugins"] = entries
                    self.write_json(path, candidate)
                    with self.assertRaisesRegex(ValueError, "unexpected listed plugin"):
                        BUILDER.validate_repository(self.root, self.plugin, self.mcp)
            self.write_json(path, original)

    def test_builder_enforces_portable_listing_lengths(self):
        for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
            for length in (0, limit, limit + 1):
                with self.subTest(field=field, length=length):
                    candidate = copy.deepcopy(self.plugin)
                    candidate["extensions"]["com.openai"]["interface"][field] = "x" * length
                    files = dict(self.files, **{"plugin.json": json.dumps(candidate).encode()})
                    if length == limit:
                        BUILDER.validate(files)
                    else:
                        with self.assertRaisesRegex(ValueError, f"listing length: {field}"):
                            BUILDER.validate(files)

    def test_build_is_reproducible_and_contains_only_reviewed_plugin_bytes(self):
        extra = self.root / "plugins/3xmr/unlisted.txt"
        extra.write_text("Must stay out of the archive.")
        outputs = [Path(self.temp.name) / name for name in ("one.zip", "two.zip")]
        for output in outputs:
            result = self.build(output)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["version"], "0.2.2")
            self.assertEqual(report["structural_validation"], "passed")
            self.assertFalse(report["submission_ready"])
            self.assertEqual(report["sha256"], hashlib.sha256(output.read_bytes()).hexdigest())
            with zipfile.ZipFile(output) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(archive.namelist(), sorted(f"3xmr/{name}" for name in BUILDER.FILES))
                self.assertEqual(len(archive.namelist()), 7)
                for name, expected in self.files.items():
                    self.assertEqual(archive.read(f"3xmr/{name}"), expected)
        self.assertEqual(outputs[0].read_bytes(), outputs[1].read_bytes())

    def test_build_never_overwrites_existing_output(self):
        output = Path(self.temp.name) / "existing.zip"
        output.write_bytes(b"keep the prior package")
        result = self.build(output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("FileExistsError", result.stderr)
        self.assertEqual(output.read_bytes(), b"keep the prior package")

    def test_build_rejects_output_inside_plugin(self):
        output = self.root / "plugins/3xmr/new.zip"
        result = self.build(output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("archive must be outside plugin", result.stderr)
        self.assertFalse(output.exists())

    def test_build_rejects_linked_file_and_parent(self):
        plugin = self.root / "plugins/3xmr"
        icon = plugin / "assets/icon.png"
        outside = Path(self.temp.name) / "outside.png"
        shutil.copyfile(icon, outside)
        icon.unlink()
        icon.symlink_to(outside)
        output = Path(self.temp.name) / "linked.zip"
        result = self.build(output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing or linked file: assets/icon.png", result.stderr)
        self.assertFalse(output.exists())
        icon.unlink()
        shutil.copyfile(outside, icon)
        assets = Path(self.temp.name) / "outside-assets"
        (plugin / "assets").rename(assets)
        (plugin / "assets").symlink_to(assets, target_is_directory=True)
        result = self.build(output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("linked parent", result.stderr)
        self.assertFalse(output.exists())

    def test_build_checks_registry_before_creating_archive(self):
        candidate = copy.deepcopy(self.server)
        candidate["version"] = "0.2.0"
        self.write_json("server.json", candidate)
        output = Path(self.temp.name) / "stale.zip"
        result = self.build(output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("registry version", result.stderr)
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
