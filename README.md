# 3XMR Research Plugin

Connect your own AI agent to **3XMR live market intelligence and historical
research** at [toolbox](https://toolbox.3xmr.com). The authenticated MCP endpoint is
`https://toolbox.3xmr.com/mcp` (1-click client setup at `https://lab.3xmr.com/connect/`). Start every session
with `whoami`, then `guide`: the server's tool list, your entitlements, source
clocks and capability flags determine what you can use.

This package follows Mission v0.8 ([how 3XMR works](https://lab.3xmr.com/docs/)).
Serves: 3xmr#M1, 3xmr#M2, 3xmr#M11.

## Connect

Self-serve **Free Live** access is provisioned on sign-in at
[your 3XMR account](https://toolbox.3xmr.com/portal/account) using **GitHub**
(currently enabled in production; any additional providers shown on the sign-in
page apply only when enabled there—each provider creates a separate unlinked
account even when the email address matches, so always reconnect with the same
provider), or follow the interactive client guides at
[the 3XMR connection page](https://lab.3xmr.com/connect/). Connect your MCP client
through **OAuth 2.1 with S256 PKCE**; **Dynamic Client Registration (DCR)** is
supported for unregistered public PKCE clients. Clients that use bearer tokens
can create a scoped `qma_` API key on the account page and store it in their own
credential store; this repository contains no keys, and 3XMR does not ask for
your AI-provider password or API key.

| Client | 1-Click / CLI Setup & First-Turn Check |
| --- | --- |
| **Claude (Web, Desktop & Mobile)** | Open the [1-click pre-filled Claude connector](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=3XMR&connectorUrl=https%3A%2F%2Ftoolbox.3xmr.com%2Fmcp) (or [Claude setup guide](https://lab.3xmr.com/connect/#claude)) and complete OAuth. *Manual fallback:* **Customize → Connectors → Add custom connector** with URL `https://toolbox.3xmr.com/mcp`, leaving optional OAuth Client ID and Client Secret blank. In a new chat composer, click **`+` → Connectors → toggle `3XMR` ON** before sending your prompt. *(Team/Enterprise workspaces require an organization owner to register the custom connector first.)* |
| **Claude Code** | Run `/plugin marketplace add wrightpt/3xmr-plugins` then `/plugin install 3xmr@3xmr` (or direct HTTP MCP: `claude mcp add --transport http 3xmr https://toolbox.3xmr.com/mcp`), then run `/mcp` inside Claude Code to finish browser OAuth sign-in. |
| **ChatGPT (Web & Desktop)** | Open the [3XMR Research plugin listing](https://chatgpt.com/plugins/plugin_asdk_app_6af60f3424a88191a1463dee66a52d8e?q=3XMR+Research) or follow the [ChatGPT setup guide](https://lab.3xmr.com/connect/#chatgpt) (*Custom MCP fallback:* requires an eligible paid ChatGPT plan with **Settings → Connectors / Developer Mode** enabled, plus workspace admin approval on Business/Enterprise: *Plugins → `+` → Add custom MCP server → Name `3XMR`, URL `https://toolbox.3xmr.com/mcp`, Auth `OAuth` → Create & install*). Start your first message with **`@3XMR`** so ChatGPT invokes `whoami` → `guide` instead of generic web search. |
| **Codex** | Run `codex plugin marketplace add wrightpt/3xmr-plugins`, then `/plugins` → **3XMR** → Install (or add the server directly with `codex mcp add 3xmr --url https://toolbox.3xmr.com/mcp && codex mcp login 3xmr`). |
| **Gemini (Connected Apps & Gemini CLI)** | In [Gemini Connected Apps](https://gemini.google.com/apps) ([Gemini setup guide](https://lab.3xmr.com/connect/#gemini)), add custom server `https://toolbox.3xmr.com/mcp` using the paste-only public-PKCE DCR callback URI `https://vertexaisearch.cloud.google.com/oauth-redirect` (paste into the redirect field only—do not open that URL directly—and leave any client-secret field empty). In Gemini CLI, run `gemini mcp add --scope user --transport http 3xmr https://toolbox.3xmr.com/mcp` (which writes `"httpUrl": "https://toolbox.3xmr.com/mcp"` in `~/.gemini/settings.json`) followed by **`/mcp auth 3xmr`** (or authenticate headlessly with `X-API-Key`). *(Gemini is a text-only MCP host and presents deterministic structured facts rather than rendering the interactive Market Card v5 HTML widget.)* |
| **Cursor, Grok & other MCP clients** | **Cursor:** use `cursor://anysphere.cursor-deeplink/mcp/install?name=3XMR&config=eyJ1cmwiOiJodHRwczovL3Rvb2xib3guM3htci5jb20vbWNwIn0=` (or *Settings → MCP & Indexing → Streamable HTTP `https://toolbox.3xmr.com/mcp`*, returning via `cursor://` OAuth). **Grok:** open [Grok Connectors](https://grok.com/connectors) → *Add custom connector* → `https://toolbox.3xmr.com/mcp`. **Other/headless MCP clients:** connect to `https://toolbox.3xmr.com/mcp` (`streamable-http` / `http`) via OAuth 2.1 (S256 PKCE / DCR) or a scoped `qma_` API key from [your 3XMR account](https://toolbox.3xmr.com/portal/account). |

## Use the available capabilities

- **Market Card v5:** `market_snapshot` supplies live market facts and, in
  hosts supporting MCP Apps, the card. `regime_state` supplies deterministic
  setup verdicts, levels and missing-data checks. Text-only hosts explain
  those same returned facts without claiming to have displayed a card. Inline
  display is preferred; thread/fullscreen and selected-item context depend on
  host support, and metadata does not establish native-host acceptance.
- **Fill forensics:** `audit_trader_fills` compares a supplied public account's
  fills with the historical book and costs. It does not read private balances
  or positions or place orders. Entitlements and coverage still apply.
- **Private paper calls:** `paper_call_state` reads your account's paper-call
  history and current state. Locking or resolving a call happens on the
  signed-in [3XMR Market Card](https://toolbox.3xmr.com); the MCP tool is read-only and does
  neither.
- **Historical research:** use `research_catalog_search`, `research_discover`,
  `research_data_freshness`, and bounded `research_query` reads. Cite venue,
  instrument, UTC window, event/receipt clocks, units, missingness and costs.

The [public server catalog](https://toolbox.3xmr.com/agent.json) advertised these
15 tools on 2026-12-06: `whoami`, `guide`, `research_catalog_search`,
`research_discover`, `research_query`, `research_data_freshness`,
`audit_trader_fills`, `market_snapshot`, `metric_timeseries`, `liquidity_state`,
`flow_state`, `derivatives_state`, `data_coverage`, `regime_state`, and
`paper_call_state`. This dated catalog observation is not a grant to an account
or proof that every data source is currently fresh. Refresh discovery on your
own connection. No runner execution is advertised as enabled.

## Tiers and research boundaries

The unified storefront advertises the following tiers; check your account for
current quotas, entitlements, billing availability and enabled features.
Researcher/Invited boundaries below describe deployed server behavior verified
by source tests, not a completed customer subscription or paid-user acceptance.

| Boundary | Free Live | Researcher / Invited |
| --- | --- | --- |
| Price / call budget | $0; 40 live calls/day | Researcher $19/month; 400/day. Invited limits come from the account. |
| Public-fill preview | Explicit public wallet; up to 72 hours; at most 10 costliest fills | No Free clamp; published source/window limits still apply |
| Source scan ceiling | May narrow to the final hour, with actual bounds and omitted period disclosed | Published source limits still apply |
| Saved Leak Coach wallet | Requires Researcher or Invited | Save/manage through the account page |
| Spread-cutoff evaluation (`max_spread_bps`) | Requires Researcher or Invited | Available within source bounds |
| Historical view access | Requires a source grant; use a permitted `error.example` when refused | Requires a source grant; payment alone grants no view |
| Orders / signing / custody | None | None |

### Four starter prompts

Paste any of the self-contained, zero-placeholder prompts below directly into
your connected agent (optional browser-local wallet interpolation that sends no
network request and stores no address on paste is also available on the
[3XMR starter cards page](https://lab.3xmr.com/#starters)):

- **Fill preview (Leak Coach):** “Use 3XMR: call `whoami` then `guide`. Pause and
  ask me for a public Hyperliquid `0x` address—do not call `audit_trader_fills`
  yet. Once I reply with an address, run a Free 72-hour fill preview
  (`detail="full"`, no spread cutoff) and report up to 10 costliest fills, actual
  UTC coverage, and any `free_preview_source_bound` omitted interval.”
- **XMR microstructure & toxicity:** “Use 3XMR: call `whoami` then `guide`, then
  `market_snapshot` and `regime_state` for `XMR`. Check execution toxicity and key
  levels; cite source times and abstain if data is stale or missing.”
- **BTC + Kalshi BRTI basis:** “Use 3XMR: call `whoami` then `guide`, then
  `market_snapshot` for `BTC`. Compare Kalshi fair odds and BRTI basis with
  quadratic taker fees and expiry. Identify missing inputs; do not place an order.”
- **Paper-call scorecard (`paper_call_state`):** “Use 3XMR: call `whoami` then
  `guide`, then `paper_call_state(limit=10)` to summarize my locked directional
  paper calls, entry clocks, expiry status, and scored outcomes. Note that new
  calls are locked on the signed-in web Market Card rather than via MCP.”

A plan label grants no data by itself. Research Autopilot and registered-runner
experiments require `whoami.live.execution_enabled = true` **and** an advertised
submission tool; a queued receipt or drafted plan is not an executed experiment.
Do not describe absent compute, uploads, sharing or scheduling as live.

Research is private by default. Open Quant Lab hypothesis prompts are for critique and
research planning; publishing customer research requires explicit opt-in. No tool
places brokerage orders, takes custody, signs wallets or promises profits.
The separate `3xmr-swarm` plugin remains unlisted in both marketplaces.

## Package layout & policies

- `.agents/plugins/marketplace.json` — Codex marketplace (`0.2.2`)
- `.claude-plugin/marketplace.json` — Claude Code marketplace (`0.2.2`)
- `plugins/3xmr/plugin.json`, `mcp.json` — portable/OpenAI manifests (`0.2.2`)
- `plugins/3xmr/.claude-plugin/plugin.json`, `.mcp.json` — Claude Code manifests (`0.2.2`)
- `plugins/3xmr/skills/3xmr-research/SKILL.md` — shared server-led workflow
- `server.json` — Official MCP Registry manifest (`com.3xmr/research`, `0.2.2`)
- Policies & support: [Privacy Policy](https://lab.3xmr.com/privacy/) · [Terms of Service](https://lab.3xmr.com/terms/) · [Support](https://lab.3xmr.com/support/)

Both MCP manifests point to the same HTTPS endpoint. Their transport labels
(`streamable-http` and `http`) follow their respective client formats.
