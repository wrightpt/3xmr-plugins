# Directory preparation

Serves: 3xmr#M1, 3xmr#M2.

This repository's plugin is named `3xmr`. It is not an export of the separately
installed `3xmr-research` directory release. Preserve both identities. Before any
future portal upload, establish the intended existing plugin and publisher; do
not create a duplicate or replace a release already under review.

Build a local preparation ZIP with Python 3.9 or newer:

```sh
python3 scripts/build-directory-package.py --output /absolute/output/3xmr-0.2.2.zip
```

The output must not exist. The builder includes only the seven named plugin
files, synchronizes the checks for both clients and their marketplace versions,
checks the registry manifest against the source plugin, validates listing lengths,
icon dimensions, five positive and three negative cases, and reopens the ZIP to
check its paths, exact inventory and bytes. Marketplaces, credentials, app
bindings, root `server.json` and preparation evidence stay outside the plugin ZIP. No server,
skill permission, or account entitlement is added by packaging.

The icons are reused unchanged from the existing 3XMR Research 0.2.9 package:
512 × 512 logo and 128 × 128 composer icon. Patrick Wright is the publisher named
by that package and the public support page; this does not attest that any
particular directory organization is verified.

## Official MCP Registry manifest

The tracked root `server.json` describes the remote server as
`com.3xmr/research`, version `0.2.2`. Its production transport and endpoint come
from `plugins/3xmr/mcp.json`; its version, display title, repository URL and
website come from `plugins/3xmr/plugin.json`. The short registry description
summarizes the same live and entitled historical capabilities. Both registry
title and description must be 1–100 characters. The builder rejects drift
between these manifests; it does not publish to the registry.

The apex `3xmr.com` DNS TXT verification record is live: on December 6, 2026 UTC,
`dig +short TXT 3xmr.com` returned an MCPv1 record with `k=ed25519` and a
32-byte public key. This is the domain proof for the reverse-DNS namespace,
following the [Official MCP Registry authentication guide](https://modelcontextprotocol.io/registry/authentication).
It establishes DNS publication, not a completed registry login, registry
publication, or any directory portal's separate domain verification.

Run the focused unit and schema tests (Python 3.9+; install
`requirements-test.txt` into a test environment if `jsonschema` is absent):

```sh
python3 -B -m unittest discover -s tests -p 'test_directory_bundle.py' -v
```

The tests use the unmodified, pinned
[2025-12-11 registry schema](https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json)
stored under `tests/schemas/`, so validation needs no network. They check
`0.2.2` parity across both clients, both marketplaces and the registry, schema
and character limits, deterministic ZIP bytes, exclusive output creation,
source containment, and rejection of inconsistent discovery metadata.

## Current preparation limitations

On December 6, 2026 UTC, the unified public storefront, its BTC/XMR market
preview, and the MCP card HTML resource responded successfully. The public
catalog advertised fifteen read-only tools with boolean annotations. These
observations establish public discovery and preview behavior, not successful
authenticated invocation for a new account or host.

- This version links to `https://lab.3xmr.com/privacy/` and `/terms/`. Its merge
  follows the aligned site's live publication and verification; those pages
  describe the bounded Free preview, billing attribution and current membership
  boundaries. The old toolbox policy endpoints are not used as this package's
  policy coverage.
- `https://lab.3xmr.com/support/` provides the public support path. An account's
  enabled providers, rights and quotas still come from the gateway.
- The earlier 0.2.1 preparation connection refused `whoami` with `UNAUTHORIZED` and
  requested reauthentication. The documented dedicated reviewer password-login
  route returned HTTP 400 before a password could be submitted. No reviewer
  access, OAuth completion or authenticated positive-case pass is claimed.
- `awc-024n` tracks the unresolved policy pages and reviewer sign-in above.
  `awc-fjr2` tracks overlapping BTC level values in the captured public desktop
  preview. The screenshot preserves that defect; it is not desktop acceptance.
  The earlier receipt records both findings as deferred and unassigned in
  `review/readiness.json` inside the local directory-preparation bundle; this
  source/package change does not close either finding. Policy alignment alone
  does not resolve the dedicated reviewer sign-in requirement.
- Five positive and three negative cases are **drafted** in the portable
  manifest. Their execution status belongs in preparation evidence, not invented
  manifest result fields. Safe static boundary checks are not portal test runs.
- A recording of this exact live plugin in its intended host is still needed.
  Public preview PNGs are screenshots, not a recorded demo or proof of MCP Apps
  rendering in ChatGPT/Claude. Do not reuse the old historical-only recording.
- Country targeting, commerce declarations, intended verified portal identity,
  portal-specific domain verification, scans and developer attestations remain to be established
  against the intended saved version. Unknown declarations are omitted; no
  empty country list is used to imply worldwide availability.

## Deployed funnel alignment (December 6, 2026)

The release fixture `tests/fixtures/deployed-gateway-20261206.json` records the
QMA commit/image and fifteen-tool metadata observed after GitOps #428. Serving
HTTP and persistent logs passed; a temporary Free identity using deployed MCP
handlers and real mounted readers passed the preview/gate/fallback checks.
The wallet-only source-bound example actually returned the final hour and
identified the omitted period. It returned zero fills, so populated ranking,
new-customer consent, native-host rendering and payment acceptance are not
established by those checks.

The portable and Claude directory summary is exactly 136 characters:

> Read live markets, preview up to 72h of public fills, and compare BTC with Kalshi. Free or Researcher; read-only with no wallet signing.

The MCP Registry description remains separately bounded to 100 characters.
The three default prompts are text entry points to the shared skill and contain
no fabricated wallet. The site's browser-only interpolation and zero requests
on wallet paste are verified separately; an AI client's handling of pasted
conversation text remains subject to that client's behavior and privacy terms.

## Capture and evidence

Capture the unmodified public storefront in a clean browser. Keep UTC capture
and event times, cache state, viewport sizes, source URL, browser errors and the
matching public preview JSON. Element screenshots need a tall viewport so the
sticky navigation does not obscure their contents. Preserve visible stale or
missing-data states and label these as public preview captures. When capturing
`1440w` MCP App carousel images for directory listings, drive `Market Card v5`
through an MCP Apps bridge fed live `market_snapshot` (`data.sections`,
`data.kalshi`, `data.cross_venue`, `data.book_placement`, `data.decision`) and
`metric_timeseries` tool-result envelopes—never substitute
`GET /v1/public/market-preview` objects or uninitialized `WAITING` /
`Feed Incomplete` renders, and scrub operator workstation paths and personal
author emails from accompanying bundle review/evidence files.

Include listing copy, the case table, release notes, a host-demo walkthrough,
specific remaining requirements and SHA-256 file checksums beside the plugin
ZIP. Never include passwords, cookies, access tokens or private-account data.
Supply reviewer credentials only through secure portal fields during a later
authorized portal operation.

No directory upload, submission, publication or live deployment is performed by
this build command.
