# 3XMR Research Plugin

Connect your own AI agent to **3XMR live market intelligence and historical
research** at [toolbox.3xmr.com](https://toolbox.3xmr.com). The authenticated MCP
endpoint is `https://toolbox.3xmr.com/mcp`. Start every session with `whoami`,
then `guide`: the server's tool list, your entitlements, source clocks and
capability flags determine what you can use.

This package follows [Mission v0.8](https://github.com/wrightpt/repo-brain/blob/main/okf/missions/3xmr-research-arena-mission.md).
Serves: 3xmr#M1, 3xmr#M2.

## Connect

Sign in at [your 3XMR account](https://toolbox.3xmr.com/portal/account) using an
enabled provider. Connect your MCP client through OAuth 2.1 with S256 PKCE;
Dynamic Client Registration is available for supported unregistered clients.
Clients that use API keys can create a scoped `qma_` key in the account page.
Keep it in your client's credential store; this repository contains no keys.
3XMR never asks for your AI-provider password or API key.

| Agent | Installation |
| --- | --- |
| Codex | `codex plugin marketplace add wrightpt/3xmr-plugins`, then `/plugins` → 3XMR → Install |
| Claude Code | `/plugin marketplace add wrightpt/3xmr-plugins`, then `/plugin install 3xmr@3xmr` |
| ChatGPT, Claude, Gemini, Grok, Cursor or another MCP client | Follow the current connection instructions at [toolbox.3xmr.com](https://toolbox.3xmr.com), using the endpoint above where custom MCP is supported. Client availability and account requirements vary. |

## Use the available capabilities

- **Market Card v5:** `market_snapshot` supplies live market facts and, in
  hosts supporting MCP Apps, the card. `regime_state` supplies deterministic
  setup verdicts, levels and missing-data checks. Text-only hosts can explain
  those same returned facts without claiming to have displayed a card. Inline
  display is preferred; thread/fullscreen and selected-item context depend on
  host support, and metadata does not establish native-host acceptance.
- **Fill forensics:** `audit_trader_fills` compares a supplied public account's
  fills with the historical book and costs. It does not read private balances
  or positions or place orders. Entitlements and coverage still apply.
- **Private paper calls:** `paper_call_state` reads your account's paper-call
  history and current state. Locking or resolving a call happens on the
  signed-in website; the MCP tool does neither.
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

### Three starter prompts

Use the [local starter cards](https://lab.3xmr.com/#starters) to interpolate an
optional public wallet entirely in your browser. Pasting sends no request and
stores no address. Only an explicit copy button copies a prompt; choosing to
send it through your agent sends the tool input to the gateway. Never run the
`0x...` placeholder below.

- **Fill preview:** “Use 3XMR: call whoami then guide. For my public wallet
  `0x...`, call audit_trader_fills with detail=full, no spread cutoff and up to
  72 hours. Show at most ten costliest fills, actual coverage and any omitted
  interval. Ask for my real address before calling.”
- **XMR:** “Use 3XMR: call whoami then guide, then market_snapshot and regime_state
  for XMR. Check execution toxicity and key levels; cite source times and
  abstain if data is stale or missing.”
- **BTC + Kalshi:** “Use 3XMR: call whoami then guide, then market_snapshot for
  BTC. Compare Kalshi fair odds and BRTI basis with fees and expiry. Identify
  missing inputs; do not place an order.”

A plan label grants no data by itself. Research Autopilot and registered-runner
experiments require `whoami.live.execution_enabled = true` **and** an advertised
submission tool; a queued receipt or drafted plan is not an executed experiment.
Never describe absent compute, uploads, sharing or scheduling as live.

Research is private by default. Open Quant Lab hypothesis prompts are for critique and
research planning; publishing customer research requires explicit opt-in. No tool
places brokerage orders, takes custody, signs wallets or promises profits.
The separate `3xmr-swarm` plugin remains unlisted in both marketplaces.

## Package layout

- `.agents/plugins/marketplace.json` — Codex marketplace
- `.claude-plugin/marketplace.json` — Claude Code marketplace
- `plugins/3xmr/plugin.json`, `mcp.json` — portable/OpenAI manifests
- `plugins/3xmr/.claude-plugin/plugin.json`, `.mcp.json` — Claude Code manifests
- `plugins/3xmr/skills/3xmr-research/SKILL.md` — shared server-led workflow

Both MCP manifests point to the same HTTPS endpoint. Their transport labels
(`streamable-http` and `http`) follow their respective client formats.
