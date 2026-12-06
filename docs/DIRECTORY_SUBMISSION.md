# Directory preparation

Serves: 3xmr#M1, 3xmr#M2.

This repository's plugin is named `3xmr`. It is not an export of the separately
installed `3xmr-research` directory release. Preserve both identities. Before any
future portal upload, establish the intended existing plugin and publisher; do
not create a duplicate or replace a release already under review.

Build a local preparation ZIP with Python 3.9 or newer:

```sh
python3 scripts/build-directory-package.py --output /absolute/output/3xmr-0.2.1.zip
```

The output must not exist. The builder includes only the seven named plugin
files, synchronizes the checks for both clients, validates listing lengths,
icon dimensions, five positive and three negative cases, and reopens the ZIP to
check its paths, exact inventory and bytes. Marketplaces, credentials, app
bindings and preparation evidence stay outside the plugin ZIP. No server,
skill permission, or account entitlement is added by packaging.

The icons are reused unchanged from the existing 3XMR Research 0.2.9 package:
512 × 512 logo and 128 × 128 composer icon. Patrick Wright is the publisher named
by that package and the public support page; this does not attest that any
particular directory organization is verified.

## Current preparation limitations

On December 6, 2026 UTC, the unified public storefront, its BTC/XMR market
preview, and the MCP card HTML resource responded successfully. The public
catalog advertised fifteen read-only tools with boolean annotations. These
observations establish public discovery and preview behavior, not successful
authenticated invocation for a new account or host.

- `https://toolbox.3xmr.com/privacy` and `/terms` returned old Holdout Lab draft
  pages containing `{ENTITY_NAME}` and `{CONTACT_EMAIL}` placeholders. The
  existing privacy URL is retained as a declared URL, **not validated policy
  coverage**. A terms URL is deliberately absent until an applicable published
  page is verified. Do not replace either with an older historical-only policy
  while describing this live release.
- `https://lab.3xmr.com/support/` is public and provides a GitHub support path.
  Its account/release wording still describes the older historical product.
- The installed live connection refused `whoami` with `UNAUTHORIZED` and
  requested reauthentication. The documented dedicated reviewer password-login
  route returned HTTP 400 before a password could be submitted. No reviewer
  access, OAuth completion or authenticated positive-case pass is claimed.
- Five positive and three negative cases are **drafted** in the portable
  manifest. Their execution status belongs in preparation evidence, not invented
  manifest result fields. Safe static boundary checks are not portal test runs.
- A recording of this exact live plugin in its intended host is still needed.
  Public preview PNGs are screenshots, not a recorded demo or proof of MCP Apps
  rendering in ChatGPT/Claude. Do not reuse the old historical-only recording.
- Country targeting, commerce declarations, intended verified portal identity,
  domain verification, scans and developer attestations remain to be established
  against the intended saved version. Unknown declarations are omitted; no
  empty country list is used to imply worldwide availability.

## Capture and evidence

Capture the unmodified public storefront in a clean browser. Keep UTC capture
and event times, cache state, viewport sizes, source URL, browser errors and the
matching public preview JSON. Element screenshots need a tall viewport so the
sticky navigation does not obscure their contents. Preserve visible stale or
missing-data states and label these as public preview captures.

Include listing copy, the case table, release notes, a host-demo walkthrough,
specific remaining requirements and SHA-256 file checksums beside the plugin
ZIP. Never include passwords, cookies, access tokens or private-account data.
Supply reviewer credentials only through secure portal fields during a later
authorized portal operation.

No directory upload, submission, publication or live deployment is performed by
this build command.
