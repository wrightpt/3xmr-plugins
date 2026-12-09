# 3XMR Research Plugin v0.2.2 — Onboarding Audit, Launch Posts & Pilot Feedback Kit

Serves: `3xmr#M1`, `3xmr#M2`, `3xmr#M11` ([Mission v0.8](https://github.com/wrightpt/repo-brain/blob/main/okf/missions/3xmr-research-arena-mission.md)).

> **Evidence & honesty boundary:** Every capability described in this kit reflects verified `0.2.2` repository manifests, the deployed 15-tool unified gateway catalog at `https://toolbox.3xmr.com/mcp` (`quant-market-api` `196c254` / GitOps `128744d`), and the public onboarding surface at `https://lab.3xmr.com` (`3xmr-agent-lab-site` `2373f2e`). In current production GitOps, **GitHub** is the active OAuth sign-in provider (`Google` and `OpenAI` OIDC remain unwired until enabled in GitOps and verified under Cutover Gates (1)–(5); each identity provider creates a separate unlinked account even if the email matches), and self-serve MCP authentication uses **OAuth 2.1 S256 PKCE + Bounded Dynamic Client Registration (DCR)** or scoped `qma_` API keys (while **Client ID Metadata Documents / CIMD** are implemented in gateway source with pinned-DNS SSRF defenses, outbound TCP 443 to arbitrary external CIMD hosts remains blocked by `CiliumNetworkPolicy` `toolbox-public-egress` until an isolated CIMD egress path is opened). `tests/fixtures/deployed-gateway-20261206.json` (`acad5654`) records the Dec 6 deployed baseline and is scheduled for refresh alongside canonical checkout fast-forward (`U-07`) after `quant-market-api` pre-launch fixes (`feat/qma-prelaunch-swarm-fixes-20261208`) deploy and this branch merges. Hosted batch backtest runners (`M9 Research Autopilot`, `execution_enabled=false`), customer bulk uploads (`M10`), and opt-in social sharing (`The Room`, `M4`) remain gated off and are never advertised as live. No 3XMR tool places orders, signs wallets, takes custody, or promises returns.

---

## 1. v0.2.2 Cross-Client & Directory Reviewer Audit

### 1.1 Executive Verification Summary

| Surface | Baseline State (`v0.2.2` at `d36bd79`) & Branch Status | Verdict |
| --- | --- | --- |
| Manifest & marketplace parity | `plugins/3xmr/plugin.json`, `plugins/3xmr/.claude-plugin/plugin.json`, `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json`, and root `server.json` all match version `0.2.2`, endpoint `https://toolbox.3xmr.com/mcp`, and 136-char / 92-char summaries. | **Pass** |
| Official MCP Registry (`server.json`) | Validates offline against pinned `2025-12-11` schema (`com.3xmr/research`, `streamable-http`); apex `3xmr.com` Ed25519 `MCPv1` DNS TXT proof live. Registry login/publish still unexecuted. | **Pass (pre-publish)** |
| Wallet & secret hygiene | Zero `qma_` keys, private keys, 40-hex `0x` wallets, or private loopback/LAN endpoints in packaged files (`scripts/build-directory-package.py` deterministic 7-file archive check). | **Pass** |
| First-time web/app user onboarding (`README.md` vs `lab.3xmr.com/connect/`) | **Baseline (`d36bd79`):** `README.md` collapsed Claude, ChatGPT, and Gemini into one generic line without deep links, `@3XMR` cues, or Gemini's `/mcp auth 3xmr` and paste-only PKCE DCR callback URI.<br>**Branch status:** **Remediated in `README.md`** on this branch (see §1.2.A–C). | **Resolved in `README.md`** |
| External staged directory bundle (`3xmr-directory-bundle-20261206` → `3xmr-directory-bundle-v0.2.2-20261209`) | **Baseline (`20261206` bundle):** Mixed `3xmr-0.2.2.zip` with stale Dec 5 `0.2.1` `server.json`, `SHA256SUMS`, `review/readiness.json`, and `review/test-cases.md` (`P4` funding query), **and all 4 `screenshots/carousel-v0.2.2/*-1440w.png` images rendered blank `WAITING / Feed Incomplete` states** (fed `market-preview` objects rather than `market_snapshot` envelopes).<br>**Status:** Superseded by clean `0.2.2`-only bundle `3xmr-directory-bundle-v0.2.2-20261209` with live-populated `1440w` carousel captures, scrubbed paths/emails, and regenerated `SHA256SUMS`; remaining portal gates listed in §1.2.D. | **Carousel & `0.2.2` bundle remediated; portal gates remain (§1.2.D)** |

### 1.2 Onboarding Friction Audit by Persona (Baseline vs. Branch Remediation & Open Gates)

#### A. First-Time Claude Users (`claude.ai`, Claude Desktop, Mobile, Claude Code) — *Remediated in `README.md`*
1. **1-click pre-filled connector URL & manual blank-client-ID fallback (`Resolved in README.md`):** At `d36bd79`, `README.md` omitted the 1-click pre-filled deep link (`https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=3XMR&connectorUrl=https%3A%2F%2Ftoolbox.3xmr.com%2Fmcp`) and manual fallback (*Customize → Connectors → Add custom connector* with `https://toolbox.3xmr.com/mcp`, leaving optional OAuth Client ID / Client Secret blank). Both are now documented in `README.md`.
2. **Post-install connector toggle step (`Resolved in README.md`):** Added explicit instructions to click **`+` → Connectors → toggle `3XMR` ON** in a new chat composer (plus the Team/Enterprise org-owner prerequisite).
3. **Claude Code OAuth completion step (`Resolved in README.md`):** Added the direct `claude mcp add --transport http 3xmr https://toolbox.3xmr.com/mcp` alternative and explicit `/mcp` browser OAuth completion step alongside marketplace installation.

#### B. First-Time ChatGPT Users (Web & Desktop) — *Remediated in `README.md`*
1. **Direct plugin listing link, Developer Mode prerequisite & `@3XMR` turn-1 cue (`Resolved in README.md`):** Added the direct ChatGPT plugin listing URL, the paid-plan **Settings → Connectors / Developer Mode** (and Business/Enterprise workspace admin) prerequisite for Custom MCP setup, and the **`@3XMR`** first-turn invocation cue so ChatGPT calls `whoami` → `guide` rather than generic web search.
2. **Paper-call storage boundary (`Resolved in README.md`):** Added a fourth zero-placeholder starter prompt in `README.md` clarifying that `paper_call_state` is read-only over MCP while locking or resolving calls occurs on the signed-in `toolbox.3xmr.com` Market Card.

#### C. First-Time Gemini Users (Gemini Connected Apps & Gemini CLI) — *Remediated in `README.md`*
1. **Paste-only public-PKCE DCR callback URI (`Resolved in README.md`):** Documented `https://vertexaisearch.cloud.google.com/oauth-redirect` for Gemini Connected Apps (`https://gemini.google.com/apps`) as a **paste-only public-PKCE DCR callback URI** (do not open directly in a browser; leave any client-secret field blank).
2. **Gemini CLI `/mcp auth 3xmr` authentication step (`Resolved in README.md`):** Documented `gemini mcp add --scope user --transport http 3xmr https://toolbox.3xmr.com/mcp` followed by **`/mcp auth 3xmr`** (not bare `/mcp`, which only lists server status), or `X-API-Key` for headless runs.
3. **Text-only host expectation setting (`Resolved in README.md`):** Documented upfront that Gemini Connected Apps and Gemini CLI present deterministic structured facts in text rather than rendering the interactive `ui://3xmr/market-card-v5-paper-20261202.html` widget.

#### D. Directory & Registry Reviewers (OpenAI, Anthropic, Official MCP Registry) — *Remaining External & Portal Gates*
1. **Dedicated reviewer authentication & `awc-024n` (`Open external gate`):** Preparation notes record `authenticated_review_cases_passed: 0` because the legacy reviewer password-login route returned HTTP 400 and earlier test sessions required OAuth reauthentication. Directory portal submissions require either a verified dedicated reviewer credential path or explicit reviewer instructions using self-serve **GitHub OAuth** (currently wired live in production) on a dedicated clean test account.
2. **Staged directory bundle hygiene & blank-carousel recapture (`PLG-01` & `PLG-09` — `Remediated in 3xmr-directory-bundle-v0.2.2-20261209`; re-verify post-`9294f3d` deploy):** The earlier Dec 6 staging folder (`3xmr-directory-bundle-20261206`) mixed `3xmr-0.2.2.zip` with `0.2.1` `SHA256SUMS`, `server.json`, `review/readiness.json`, and `review/test-cases.md`, **and all 4 `carousel-v0.2.2/*-1440w.png` screenshots rendered blank `WAITING / Feed Incomplete` states** because the Dec 6 capture harness passed `GET /v1/public/market-preview` objects instead of `market_snapshot` envelopes. A clean `0.2.2`-only bundle (`3xmr-directory-bundle-v0.2.2-20261209`) has been built with live-populated `1440w` `market_snapshot` carousel captures, operator-neutral paths (zero workstation paths or personal emails), and regenerated `SHA256SUMS`; recapture once more after `quant-market-api` `feat/qma-prelaunch-swarm-fixes-20261208` deploys if UI copy changes on the serving image.
3. **`P4` (`audit_trader_fills`) active-wallet precondition (`Open reviewer-notes gate`):** Testing the Free top-10 `costliest_fills` cap requires a reviewer-supplied public Hyperliquid wallet with **more than 10 fills inside the effective returned window** (which can narrow from 72 hours to the **final 1 hour** with `free_preview_source_bound` when the ClickHouse scan ceiling fires). Supplying a quiet wallet yields `0` fills (`isError: false`), leaving ranking-cap verification inconclusive.
4. **Visual & packaging gates (`awc-fjr2`, `awc-cfu2`, host screencast — `Open external gates`):** Verify live desktop `#preview-card` level spacing (`awc-fjr2`), record a fresh v0.2.2 host screencast (`MP4`/`WebM`) showing live MCP App rendering + click-to-context (`ui/update-model-context`), and confirm portal upload acceptance of the top-level `3xmr/` folder inside `3xmr-0.2.2.zip` (`awc-cfu2`).
5. **Production CIMD egress gate (`PLG-03` — `Enforced in docs`):** Although `quant-market-api` PR #135 (`196c254`) added pinned-DNS Client ID Metadata Document (CIMD) validation in gateway code, `homelab-gitops` `CiliumNetworkPolicy` (`toolbox-public-egress`) restricts outbound TCP 443 to Stripe/GitHub/Google FQDNs—causing live external CIMD fetches to time out (`3s`) with `400 invalid_client`. `README.md` and Launch Post C therefore advertise **OAuth 2.1 S256 PKCE + Bounded DCR + `qma_` keys only** until either `toolbox-public-egress` opens a dedicated CIMD egress route or `client_id_metadata_document_supported` is gated off in production.

### 1.3 Missing 1-Click Setup & Starter Prompt Examples (Ready to Drop In)

1. **Placeholder-safe Leak Coach starter (avoids eager models calling literal `0x...` on turn 1):**
   ```text
   Use 3XMR: call whoami then guide. Pause and ask me for a public Hyperliquid 0x address—do not call audit_trader_fills yet. Once I reply with an address, run a Free 72-hour fill preview (detail="full", no spread cutoff) and report up to 10 costliest fills, actual UTC coverage, and any free_preview_source_bound omitted interval.
   ```
2. **Account-backed Paper Call Ledger (`paper_call_state`, zero ClickHouse quota burn):**
   ```text
   Use 3XMR: call whoami then guide, then call paper_call_state(limit=10) to summarize my locked directional paper calls, entry clocks, expiry status, and scored outcomes. Note that new calls are locked on the signed-in toolbox.3xmr.com Market Card rather than via MCP.
   ```
3. **M=20 (`0/20` Holm-Bonferroni) OOS Proof + Falsifiable Hypothesis Builder (user-facing `P5`):**
   ```text
   Use 3XMR: call whoami then guide(topic="research_here") and market_snapshot(coin="BTC"). Summarize the M=20 locked-OOS falsified strategy ledger and touch adverse-selection (Delta_AS) benchmarks, then draft a falsifiable, unexecuted hypothesis with 8/20/50 bps cost stress and an explicit rejection threshold.
   ```
4. **Historical Catalog Discovery + Runnable Entitlement Fallback (`research_discover` → `research_query` / `metric_timeseries`):**
   ```text
   Use 3XMR: call whoami, guide, and research_discover(kind="view"). Check research_data_freshness for XMR order-book and funding views, distinguish event_ts from collector receipt clocks, and run a bounded 2-minute sample query—or execute the server's returned metric_timeseries fallback if a view is not_entitled.
   ```

---

## 2. Ready-to-Publish Launch Posts (Four Audiences)

> **Pre-publish cutover & cross-repo gate (`PLG-02` / `PLG-06` / `PLG-08`):** Hold external publication of Posts A–C and 10-user pilot invites (D1/D2) until: (1) Cutover Gates (1)–(5) are verified live on `https://toolbox.3xmr.com`, (2) `3xmr-agent-lab-site` starter/legal/support updates (`U-02`, `U-03`, `U-05`, `U-06`) are live on `https://lab.3xmr.com`, and (3) `quant-market-api` pre-launch fixes (`feat/qma-prelaunch-swarm-fixes-20261208`) are deployed. Sign-in copy below names **GitHub** (currently enabled in production; mention additional OIDC providers only after they are wired and verified live in GitOps).

### Audience A — Quantitative Perp & Prediction-Market Traders

#### A1. Reddit Post (`r/algotrading`)

**Title:** We ran 20 preregistered crypto & Kalshi strategies through locked out-of-sample Holm-Bonferroni gates. 0/20 passed—so we shipped the falsification ledger and a causal L2 execution-leak auditor as a free MCP plugin

**Body:**

Most retail "AI quant" tools show you an in-sample Sharpe of 3.4, hide the 47 parameter sweeps that died on the cutting-room floor, join order books on collector receipt timestamps, and ignore what happens to a passive limit order when price actually trades through it.

Over the past two months (`2026-10-20` → `2026-12-05` locked OOS window), we ran **20 preregistered directional hypotheses (`M=20`)** across three lanes against real captured 1-second L2 books, BBO ticks, CF Benchmarks BRTI ticks, options surfaces, and cohort flows, enforcing family-wise error control (**Holm-Bonferroni at `M=20`**) plus Deflated Sharpe Ratio (DSR) and strict cost/fill realism:

- **Lane 1 — Prediction-Market Settlement (`KXBTC15M`, 4 trials → `0/4` verified):** Kalshi's quadratic taker fee `ceil(0.07 * C * P * (1 - P))` plus strict-cross binary adverse selection wiped out naive short-horizon momentum and basis-lag edges.
- **Lane 2 — Intraday Perp & Cross-Venue Microstructure (Tier-1 perps, XMR `<= $5k` clips, HIP-3 `xyz` equity perps, 11 trials → `0/11` verified):** Continuation/exhaustion and XMR spot-perp fades failed OOS cost and FWER gates. Our single strongest survivor—**`E4` HIP-3 `xyz` US open flow maker** (using confirmed 0.3 bps maker / 0.9 bps taker growth-mode fees)—posted `+99.59 bps` mean net OOS with raw bootstrap `p = 0.0055`, which corrects to **`p_Holm(M=20) = 0.11` (`DSR = 0.3571`, `N = 22 / 100` required events)**. Under our promotion rules, `0.11` is **not** live alpha; it sits in `observational_shadow_only` until `N=100` untouched events clear.
- **Lane 3 — 48h Options Vol & Cohort Positioning (5 trials → `0/5` verified):** DVOL-RV variance risk premium (`E5`) and Whale-vs-Retail L/S (`E6`, which went **`+122 bps` in development → `-114 bps` locked OOS**) both failed cleanly on untouched OOS data.

**What *did* survive out-of-sample with brutal consistency? Microstructure execution leakage and adverse selection (`Delta_AS`).**

Across locked OOS (`2026-10-20` → `2026-12-05`), true queue-cleared mid-to-mid adverse selection `Delta_AS = E[mid_ret | filled] - E[mid_ret | unfilled]` on passive touch buys measured:
- **BTC (`$1k` clip):** `-13.89 bps` (1m) / `-15.76 bps` (5m) on wall fills (`4%` fill rate); `2.25x` fill-rate jump into `-10.31 bps` (5m) during toxic sweeps.
- **SOL (`$1k` clip):** `-17.15 bps` (1m) / `-18.75 bps` (5m) on wall fills; `3.0x` toxic sweep multiplier.
- **XMR (`$5k` clip):** `-14.28 bps` (1m) / `-18.08 bps` (5m) on wall fills (`16%` fill rate).

So instead of selling fake directional signals, we packaged our live ClickHouse microstructure warehouse, the `0/20` falsified OOS ledger, causal Kalshi BRTI fair-odds math, and **Leak Coach (`audit_trader_fills`)** into a read-only **Bring-Your-Own-Agent (BYOA) MCP server** (`https://toolbox.3xmr.com/mcp`) for Claude, ChatGPT, Codex, Claude Code, Gemini, and Cursor.

**What Leak Coach (`audit_trader_fills`) actually computes on any public Hyperliquid `0x` address:**
1. **Strict causal pre-fill L2 reconstruction (zero lookahead):** Every fill on `agent.hl_trader_fills_v1` is matched strictly to the latest L2 book observation whose **venue event clock (`event_ts` / `exchange_ts`) is `<=` the fill's venue timestamp**—never collector `bucket_ts` receipt seconds. Post-fill rows cannot leak into attribution; forward markouts are isolated as `diagnostic_only`.
2. **Exact cost decomposition:** Splits realized slippage into (a) half-spread paid to cross touch, (b) L2 depth walk beyond touch, (c) signed maker/taker fee (preserving negative maker rebates and flagging non-USDC fee tokens as `fee_token_not_usd` instead of silently treating them as USD), and (d) mark-trigger vs. executable sweep divergence on stop/liquidation fills.
3. **Abstaining counterfactuals:** Reports passive near-touch + fee-delta savings as a bounded interval `[conservative_fill_prob_adjusted_usd, passive_touch_plus_fee_upper_bound_usd]` conditioned on observed resting depth and actual trade-throughs in the window. If pre-fill book coverage is missing or stale, it abstains explicitly—zero interpolation.
4. **Kalshi `KXBTC15M` & hourly `KXBTCD` BRTI basis guardrails:** `market_snapshot(coin="BTC")` pairs official `cf_web` BRTI ticks (`is_official=1`, age `<=300s`) against same-second Hyperliquid BBO ticks, flags strike-pin uncertainty zones (`NO CLEAR EDGE — STRIKE-PIN / BASIS ZONE`), and computes the highest whole-cent contract price leaving `>= 0.5¢` edge after `0.07 * P * (1 - P)` taker fees.

**Boundaries & pricing (zero-custody, read-only):**
- **Free Live ($0, auto-provisioned on verified GitHub sign-in):** Market Card v5, 40 live ClickHouse calls/day, and explicit-wallet `audit_trader_fills` previews up to 72 hours (top 10 costliest fills; discloses `free_preview_source_bound` if a heavy scan narrows to the final hour).
- **Researcher ($19/month):** 400 live calls/day, up to 30-day fill audits, saved Leak Coach wallets, and `max_spread_bps` causal pre-trade spread-ceiling skip filters over complete flat-to-flat lifecycles.
- **No orders, no wallet signing, no API keys collected, and no hosted backtest illusions:** Server-side batch backtest runners remain gated off (`execution_enabled=false`) until isolated runner qualification completes—your agent queries deterministic facts and flags unexecuted hypotheses honestly.

1-click setup for Claude, ChatGPT, Codex, Claude Code, Gemini & Cursor: **https://lab.3xmr.com/connect/**
Plugin manifests (MIT/open thin wrapper, inspect all 7 packaged files): **https://github.com/wrightpt/3xmr-plugins**

Happy to share exact OOS failure breakdowns on any of the 20 rejected trials or run Leak Coach over a public vault/leaderboard address in the comments.

---

#### A2. X / Twitter Thread (7 Posts)

**1/7**
We tested 20 preregistered crypto perp, XMR cross-venue & Kalshi BTC strategies on locked out-of-sample data (`2026-10-20` → `2026-12-05`) under `M=20` Holm-Bonferroni & Deflated Sharpe gates.

How many cleared OOS? **0 out of 20.**

Instead of hiding the graveyard, we shipped it—alongside a causal L2 fill-leak auditor—inside the 3XMR Research MCP plugin:
https://lab.3xmr.com/connect/

**2/7**
Why did `0/20` survive?
• Kalshi `KXBTC15M` (`0/4`): `ceil(0.07 * C * P * (1 - P))` quadratic taker fees + binary adverse selection crushed naive momentum.
• Whale-vs-Retail L/S (`E6`): `+122 bps` in-sample → `-114 bps` locked OOS.
• Best candidate (`E4` HIP-3 `xyz` US open flow maker): `+99.6 bps` OOS, raw `p=0.0055` → **Holm `p=0.11` (`N=22/100`)**. Kept in shadow, *not* claimed live.

**3/7**
While directional edges decayed, execution leakage & adverse selection (`Delta_AS = E[mid_ret | filled] - E[mid_ret | unfilled]`) stayed brutal OOS:
• BTC passive wall fills: `-13.9 bps` (1m) / `-15.8 bps` (5m), with a `2.25x` fill spike on toxic sweeps.
• SOL wall fills: `-18.8 bps` (5m), `3.0x` toxic sweep multiplier.
• XMR `$5k` clips: `-18.1 bps` (5m).

Stopping execution leaks beats chasing overfit signals.

**4/7**
Meet **Leak Coach (`audit_trader_fills`)** inside your own Claude, ChatGPT, Codex, or Gemini agent:
Give it *any* public Hyperliquid `0x` address (yours, a sub-account, or a public vault).
It joins every fill strictly to the latest pre-fill L2 book row (`book.event_ts <= fill.event_ts`, never collector receipt time—zero lookahead).

**5/7**
For every fill, Leak Coach breaks out:
• Half-spread paid to cross touch vs. L2 depth walk beyond touch
• Signed USDC fees (maker rebates preserved; non-USDC tokens never faked as USD)
• Stop/liquidation mark-trigger vs. sweep cost
• Conservative fill-probability-adjusted passive savings interval—or an explicit abstention if 1s book data is missing.

**6/7**
Also live on **Free Live ($0, 40 live ClickHouse calls/day, no waitlist)**:
• **Market Card v5** inline in MCP App hosts: spoof-filtered `+1 tick` persistent L2 walls, 15m taker flow & 24h empirical markout brakes.
• **BTC ↔ Kalshi fair-odds reference:** causal official CF Benchmarks BRTI basis debiasing (`<=300s`), strike-pin abstentions & post-fee max-payable cents.

**7/7**
Hard safety rules:
• 100% read-only MCP (`https://toolbox.3xmr.com/mcp`)
• Zero wallet signing, zero custody, zero orders, zero AI-provider keys collected
• Raw `0x` inputs are redacted from the 180-day operational `research_call_log` (transient ClickHouse `query_log` / error-log retention is capped at 7d / 3d) and never saved on Free

Connect Claude, ChatGPT, Claude Code, Codex, Gemini or Cursor in 60 seconds:
https://lab.3xmr.com/connect/
Open plugin repo: https://github.com/wrightpt/3xmr-plugins

---

### Audience B — Monero (`XMR`) Liquidity & Cross-Venue Microstructure Community

**Target channels:** `r/Monero` / `r/xmrtrader` / Monero Research & Matrix microstructure channels

**Title:** Tracking fragmented XMR spot vs. perp liquidity without custody or wallet keys: 1s L2 walls, Kraken/Bitfinex depth vs. Hyperliquid flow, and why "bid absorption" still loses money when 24h markouts turn negative

**Body:**

Since centralized exchange delistings reshaped Monero's market structure (including KuCoin's late-November spot exit), XMR price discovery split across two very different liquidity regimes: **resting spot books on Kraken and Bitfinex** versus **leveraged perpetuals and fast 15-minute taker sweeps on Hyperliquid and offshore derivatives venues**.

If you hold spot XMR or hedge exposure across venues, staring at a single exchange's last-trade candle hides almost everything that matters: whether resting bids are genuinely absorbing flow or getting walked through, whether perp funding is 4x overheated relative to spot, and how much adverse selection you pay on a `$5,000` clip when liquidity thins out.

We built **3XMR (`toolbox.3xmr.com`)** as a read-only market-microstructure laboratory that plugs directly into your own AI agent (Claude, ChatGPT, Claude Code, Codex, Gemini, Cursor, or any MCP client via `https://toolbox.3xmr.com/mcp`).

**What you can inspect live on XMR today:**
1. **Hyperliquid 1-second L2 depth + Cross-Venue Kraken/Bitfinex spot & multi-venue funding (`market_snapshot` & `regime_state`):**
   - Live 1-second spread, top-5 L2 book imbalance, spoof-filtered persistent resting bid/ask clusters (`+1 tick` placement ahead of sustained walls), and 15-minute net taker flow.
   - Entitled cross-venue context comparing Hyperliquid against **Kraken XMR spot book snapshots**, **Bitfinex XMR spot book snapshots**, **multi-venue XMR perpetual funding dispersion & open interest**, and the **XMR/BTC spread regime**—each stamped with its exact UTC venue event time and freshness age.
2. **The "Holding XMR Spot" view & two-timescale markout safety brake:**
   - Market Card v5 opens XMR on a dedicated **Holding XMR spot** tab: does the current derivatives/flow reading justify selling spot over the next hour, or waiting? If a flow clock is stale or missing, it tells you to wait—never guesses.
   - **Empirical markout calibration:** When resting bids absorb heavy selling (`buy_absorption >= 58`), naive indicators flash green. Our engine cross-checks that setup against **non-overlapping 24-hour 1-hour forward markouts** on XMR. If prior absorption setups over the past 24h averaged negative 1h markouts (a slow spot/perp bleed), the verdict automatically flips to **`Wait — 24h markouts negative`** with the exact bps mean, hit rate, and sample size `n`.
3. **Measured XMR `$5,000`-clip execution benchmarks (locked OOS `2026-10-20` → `2026-12-05`):**
   - In our `M=20` locked out-of-sample audit, XMR spot-perp fade trials failed strict Holm-Bonferroni promotion gates (and we publish those `0/20` rejections openly instead of cherry-picking).
   - Meanwhile, measured queue-cleared mid-to-mid adverse selection (`Delta_AS`) on `$5,000` XMR passive touch fills clocked **`-14.28 bps` at 1m and `-18.08 bps` at 5m (`16%` wall fill rate; `-15.30 bps` 5m on toxic sweeps)**—quantifying why spread + fee math must precede any XMR execution.

**Privacy & non-custodial architecture (verify, don't trust):**
- **Zero Monero wallets, zero view keys, zero seed phrases, zero exchange API keys.** The plugin (`github.com/wrightpt/3xmr-plugins`) contains 7 static JSON/Markdown/PNG files—no local binary, no `stdio` script scanning your machine, and no order or signing endpoints.
- **No stakes or token gimmicks in Research:** The Open Quant Lab moves zero money (our experimental Swarm stake lane is completely separate, unlisted, and shadow-only `sXMR`).
- **Free Live tier ($0):** 40 live ClickHouse calls/day + Market Card v5 immediately on sign-in (or use a scoped `qma_...` bearer key in headless CLI workflows).

**Try this exact first prompt after connecting at https://lab.3xmr.com/connect/:**
> `Use 3XMR: call whoami then guide, then market_snapshot and regime_state for XMR. Compare Hyperliquid L2 depth and 15m taker flow with Kraken/Bitfinex spot books and funding dispersion, cite every source clock, and abstain if any feed is stale.`

---

### Audience C — AI Agent & MCP App Builders ("Vibe Coding is Life" / MCP Community)

**Target channels:** MCP Discord / `r/mcp` / Vibe Coding is Life / Hacker News (`Show HN`) / X AI-engineering builders

**Title:** Show HN / MCP Builders: How we built a zero-hallucination ClickHouse market-research MCP server (`2026-07-28`) with triple-clock provenance, OAuth 2.1 S256 PKCE + bounded DCR, and an interactive MCP App (`Market Card v5`)

**Body:**

Connecting an LLM directly to live financial time-series data usually fails in three predictable ways:
1. **Context-window explosion & hallucinated math:** Dumping 5,000 raw tick rows into tool output causes the model to eyeball standard deviations in prose.
2. **Silent lookahead bugs:** Joining trades and order books on collector `bucket_ts` receipt timestamps leaks 100–800ms of future book state into "pre-trade" features.
3. **OAuth friction across heterogeneous MCP clients:** ChatGPT and Claude use pre-registered OAuth clients, Cursor and CLI harnesses expect RFC 7591 Dynamic Client Registration (DCR) with custom URI schemes (`cursor://`), and Gemini Connected Apps uses a public-PKCE DCR callback URI (`vertexaisearch.cloud.google.com/oauth-redirect`).

We just shipped **3XMR Research v0.2.2** (`https://toolbox.3xmr.com/mcp`, thin plugin repo at `https://github.com/wrightpt/3xmr-plugins`, namespace `com.3xmr/research` with apex Ed25519 `MCPv1` DNS TXT proof on `3xmr.com`). Here are the three architectural patterns that worked best in production:

#### 1. Server-Truth Gate (`whoami` → `guide`) & Triple-Clock ClickHouse Isolation
- **Thin skill, fat server contract:** The packaged `SKILL.md` never hardcodes schemas or claims capabilities are live. Every session begins with `whoami` (reporting live entitlements, quota, `clickhouse_live`, and `execution_enabled`) followed by `guide`.
- **Three explicit clocks on every read:** ClickHouse `agent.*` views (`SQL SECURITY DEFINER` under a `readonly=1, allow_ddl=0` profile) separate **venue event time (`event_ts` / `exchange_ts`)**, **collector receipt time (`bucket_ts`)**, and **warehouse insert time (`inserted_at`)**, returning `age_seconds` and per-view `green`/`yellow`/`red` thresholds. Views without proven decision-time prefix invariance carry `PIT_UNVERIFIED` vs. `VERIFIED_PREFIX_INVARIANT`.
- **Fail-closed abstentions + teaching `error.example` envelopes:** Zero synthetic fallback rows in user-facing paths. Every tool returns a compact structured envelope (`summary`, `key_numbers`, `diagnostics`, `caveats`, `next_actions`, `handle`). When a Free caller hits `not_entitled` on a restricted historical view, the error payload includes a runnable `error.example` (e.g., 24h `metric_timeseries` funding or 2h book/flow) that works on the *same* connection, and we measure 300-second follow-through (`followed_next_action`) without logging raw prompts or saving raw wallet strings in `research_call_log`.

#### 2. Streamable HTTP MCP (`2026-07-28`) with OAuth 2.1 S256 PKCE, Bounded DCR & Egress-Gated Defense in Depth
- Speaks Streamable HTTP MCP `2026-07-28` (with backward compatibility for `2025-11-25`, `2025-06-18`, and `2025-03-26`), serving RFC 8414 Authorization Server metadata, RFC 9728 Protected Resource Metadata (`/.well-known/oauth-protected-resource/mcp`), and RFC 9207 `iss` parameters.
- **Bounded DCR (`POST /oauth/register`):** Supports public `S256` PKCE clients (`token_endpoint_auth_method="none"`) with strict redirect validation (`https://`, RFC 8252 loopback HTTP redirects, `cursor://`; rejecting `javascript:`, `data:`, fragments, and embedded credentials) and automatic reclamation of expired unconsented DCR sessions (capped at 1,024 dynamic / 1,200 total clients) while preserving audit and refresh-token replay detection, alongside stateless MCP `initialize` capability retention and scoped `qma_...` bearer keys for headless scripts.
- **Why external CIMD stays behind an explicit egress gate:** While our OAuth domain layer implements pinned-DNS, lock-free Client ID Metadata Document (CIMD) validation in source, our Kubernetes `CiliumNetworkPolicy` (`toolbox-public-egress`) deliberately restricts pod outbound TCP 443 to an explicit FQDN allowlist (Stripe and configured OAuth IdPs) rather than granting an MCP gateway unrestricted outbound internet egress. Until an isolated CIMD egress proxy is qualified, public clients connect cleanly via pre-registered OAuth, bounded PKCE DCR, or scoped `qma_` keys.

#### 3. Interactive MCP App (`Market Card v5`, `ui://3xmr/market-card-v5-paper-20261202.html`)
- `market_snapshot` attaches an MCP App UI resource (`preferredDisplayMode: "inline"`, `availableDisplayModes: ["inline", "fullscreen"]`, `thread` entrypoint, `visibility: ["model", "app"]`).
- **Bidirectional selection context (`ui/update-model-context`):** Clicking an L2 liquidity wall, toxicity gauge, BRTI basis badge, or cross-venue spread inside the rendered card pushes structured item context directly into the host conversation; clicking again emits `content: []` to clear selection cleanly (backed by 46 Node card unit tests).
- **Graceful CLI fallback:** Terminal hosts (`Claude Code`, `Codex`, `Gemini CLI`) receive the exact same deterministic JSON facts from `market_snapshot` and `regime_state` and render clean text summaries without pretending a UI widget was displayed.

Test the live endpoint (`Free Live`: 40 ClickHouse calls/day on verified sign-in) or inspect the manifest/schema test suite:
- 1-click client connectors (Claude, ChatGPT, Codex, Claude Code, Gemini, Grok, Cursor): **https://lab.3xmr.com/connect/**
- Plugin bundle & offline `server.json` validator: **https://github.com/wrightpt/3xmr-plugins**

---

### Audience D — 10-User Pilot DM Invite Template

#### D1. Initial Cold / Warm DM (X, Telegram, Discord — <= 120 words)

> Hey `<Name>` — saw your notes on `<Hyperliquid execution / Kalshi BTC markets / XMR liquidity / MCP agents>` and wanted to invite you to a small **10-user pilot** for **3XMR Research (`toolbox.3xmr.com`)** before we push our directory listings public.
>
> It plugs straight into your own Claude, ChatGPT, Claude Code, Codex, Gemini, or Cursor via read-only MCP (`https://toolbox.3xmr.com/mcp`) and gives your agent:
> 1. **Leak Coach (`audit_trader_fills`):** causal pre-fill 1s L2 reconstruction on *any* public Hyperliquid `0x` address (half-spread crossed vs. depth walk vs. fees—no lookahead).
> 2. **Market Card v5:** live 1s L2 walls, 24h empirical markout brakes, XMR Kraken/Bitfinex cross-venue depth, and Kalshi BTC fair-odds after `0.07*P*(1-P)` fees + BRTI basis.
>
> Zero custody, zero wallet signing, zero API keys collected (you can even test Leak Coach on a public leaderboard wallet so you don't link your own `0x`).
>
> Up for a **10-minute unassisted spin** this week + 3 blunt feedback questions? Happy to unlock a complimentary **Researcher pilot tier (400 calls/day + 30-day fill audits & spread-cutoff simulations)** on your account.

#### D2. Fast Follow-Up Reply Once They Say "In"

> Awesome—thank you! Do it completely unassisted first so we see where onboarding still stumbles:
>
> 1. **Connect your preferred client (60s):** https://lab.3xmr.com/connect/ (pick Claude, ChatGPT, Codex, Claude Code, Gemini, or Cursor; sign in with **GitHub** to auto-start Free Live, and always use the same sign-in provider across web and MCP since different providers create separate unlinked accounts even if the email matches—then send me your GitHub handle/email so I can enable your Researcher pilot allowance after your first Free query).
> 2. **Run one live market check + one fill audit (paste directly into your connected agent):**
>    - *Market + Kalshi BRTI check:* `Use 3XMR: call whoami then guide, then market_snapshot for BTC. Compare Kalshi fair odds and BRTI basis with quadratic taker fees and expiry. Identify missing inputs; do not place an order.`
>    - *Zero-placeholder Leak Coach audit:* `Use 3XMR: call whoami then guide. Pause and ask me for a public Hyperliquid 0x address—do not call audit_trader_fills yet. Once I reply with an address, run a Free 72-hour fill preview (detail="full", no spread cutoff) and report up to 10 costliest fills, actual UTC coverage, and any free_preview_source_bound omitted interval.` *(Reply with your own public `0x` or any active Hyperliquid vault/leaderboard `0x`.)*
> 3. **Optional bonus:** lock one 1h or 4h directional paper call on the signed-in `toolbox.3xmr.com` Market Card, then ask your agent: `Use 3XMR: check paper_call_state(limit=5)`.
>
> Reply with the **very first moment anything felt slow, confusing, refused, or skeptical**—broken UX notes are worth 10x more to us than compliments.

---

## 3. Realistic User Feedback & Objection Matrix (Top 8)

| # | Skeptical Question / Failure Mode | Underlying System Reality | Crisp Factual Response (Copy-Ready) |
| --- | --- | --- | --- |
| **1** | **"Your Market Card v5 says Kalshi `KXBTC15M` fair odds are 58% ('Buy Up at 54¢ or less') and shows `$100` hourly strikes, but Kalshi's actual listed strike is `$14` different and the live Kalshi ask is 62¢. Are you serving fake Kalshi quotes?"** | `kalshi_odds.py`, `kalshi_brti_basis.py`, and `market.py` (`reference_note`) compute deterministic **reference estimates** from Hyperliquid + official CF Benchmarks BRTI—not live Kalshi orderbook quotes or listed contract metadata. | **They are deterministic reference fair-value estimates, never live Kalshi quotes or listed strikes.** For `KXBTC15M`, 3XMR uses the prior-minute Hyperliquid BTC mid as the strike proxy and 2-hour 1m realized vol (`sigma * sqrt(minutes_left)`). For hourly `KXBTCD`, it debiases Hyperliquid mid using causal official `cf_web` BRTI ticks (`is_official=1`, age `<=300s`; failing open to `basis_available=false`, never `0`). If BTC sits inside the strike-pin/basis uncertainty zone (`$15` debiased / `$65` raw floor, `1.35x` vol buffer), the card abstains (`NO CLEAR EDGE — STRIKE-PIN / BASIS ZONE`). "Max payable ¢" deducts Kalshi's `0.07 * P * (1 - P)` taker fee + `0.5¢` minimum edge per contract—always check the exact listed Kalshi strike, order-level fee rounding, and live ask before trading externally. |
| **2** | **"No chance I'm pasting my main Hyperliquid `0x` wallet into an AI chat so you (or OpenAI/Anthropic) can link my identity to my PnL."** | `lab.3xmr.com/#starters` interpolates locally in browser JS (0 network requests); once sent in chat, both the user's AI host and 3XMR receive the tool argument. `fills_audit.py` executes a read-only ClickHouse query against public `agent.hl_trader_fills_v1`, redacts raw wallets from the 180-day `research_call_log` (while ClickHouse `system.query_log` retains query parameters up to 7 days and error logs up to 3 days per `lab.3xmr.com/privacy/#research`), and never saves a wallet on Free. | **Good OpSec—and you never need to paste your main wallet to test or use Leak Coach.** First, any browser-side interpolation on `lab.3xmr.com/#starters` runs 100% locally in JavaScript (zero network calls, zero storage). Second, when you send the prompt in chat, your AI provider sees the message under its own privacy terms, while 3XMR matches the address via a read-only ClickHouse query against the public `agent.hl_trader_fills_v1` venue feed—**redacting raw wallet addresses from the 180-day operational `research_call_log` and never saving the address on Free Live** (transient ClickHouse `query_log` retention is capped at **7 days** and error logs at **3 days**, as disclosed at `lab.3xmr.com/privacy/#research`). To evaluate Leak Coach with zero personal linkage, paste **any public Hyperliquid leaderboard, vault, or burner execution address** first. |
| **3** | **"Free Live capped my Leak Coach audit at 72 hours / 10 fills—or narrowed it to the last 1 hour with `free_preview_source_bound` and `0` fills—and threw `not_entitled` when I asked for 30 days or `max_spread_bps`. Why?"** | `product_access.py` & `FUNNEL_TELEMETRY.md`: Free clamps `audit_trader_fills` to `<=72h` and top-10 costliest fills, retrying once on the final 1h if ClickHouse's shared scan ceiling trips. Researcher ($19/mo) allows up to 30 days (`AUDIT_MAX_WINDOW_SECONDS`), saved wallets, and `max_spread_bps`. | **Free Live ($0, 40 calls/day) is a bounded live preview, and it discloses every clamp rather than hiding missing hours.** Free previews scan up to **72 hours** (`free_preview_clamped`) and return up to the **10 costliest fills** for an explicit wallet. If a high-activity 72h scan hits ClickHouse's shared-reader scan guard, the server runs one automatic fallback over the **final 1 hour** and flags `free_preview_source_bound` + `truncated=true` so you see the exact omitted 71h window (`0` fills means an inactive window, never "zero slippage"). **Researcher ($19/mo, 400 calls/day)** removes the 72h/top-10 clamp (up to **30 days**, 7d default), enables **saved Leak Coach wallets**, and unlocks **`max_spread_bps`** causal pre-trade spread-ceiling skip simulations over flat-to-flat perp lifecycles. |
| **4** | **"Your card says `Spot/Book Bid Absorption` (bullish bias), yet right underneath `safe_to_buy` says `Wait — 24h markouts negative` or `Caution — bid passive walls`! Why does your own UI contradict itself?"** | `market-card-v5.html` (`dip_absorption` + `bullCalNeg` + `stand_down_toxic`) & `regime.py`: separates instantaneous L2/15m absorption (`buy_absorption >= 58`, `sell_froth < 48`) from (a) trailing 24h non-overlapping 1h forward regime markouts and (b) 1s execution-toxicity / ask-wall imbalance (`stand_down_toxic`). | **Those are two deliberate microstructure safety brakes against catching falling knives or crossing into toxic ask walls.** Instantaneously (`1s` book + `15m` taker flow), resting L2 bids *are* absorbing sell flow (`buy_absorption >= 58`). First, if **non-overlapping 24h empirical 1h forward markouts** for that regime on that coin are negative (passive walls repeatedly breaking lower; locked-OOS `Delta_AS` is `-15.8 bps` on BTC and `-18.1 bps` on XMR 5m after passive wall fills), `safe_to_buy` overrides `"favorable"` to **`Wait — 24h markouts negative`** with the exact mean bps, hit rate, sample count `n`, and support stabilization level. Second, when 24h calibration is non-negative while instantaneous 1s toxicity / overhead ask-wall depth triggers `stand_down_toxic`, `safe_to_buy` downgrades to **`Caution — bid passive walls`** (`scale_passive`) so buyers rest passive bids ahead of persistent L2 support walls rather than crossing the spread. |
| **5** | **"Every crypto app claims 'non-custodial.' How do I verify for myself that installing 3XMR can't place trades, sign transactions, read private balances, or exfiltrate local keys?"** | `3xmr-plugins` has 7 static text/image files (`streamable-http` / `http` remote URL only, no `stdio` binary). All 15 gateway tools on `toolbox.3xmr.com/agent.json` are read-only over `SQL SECURITY DEFINER` ClickHouse views (`readonly=1, allow_ddl=0`). | **Four things you can verify independently in 2 minutes:** (1) Inspect `github.com/wrightpt/3xmr-plugins` (`mcp.json` / `.mcp.json` / `server.json`): there is **no `stdio` local executable, no `npx`/`pip` package, and zero filesystem or environment-variable access**—only remote HTTPS to `https://toolbox.3xmr.com/mcp`. (2) Fetch `https://toolbox.3xmr.com/agent.json` or run `tools/list`: all 15 tools are read-only market/catalog/ledger reads with zero order, transfer, withdrawal, or key-input parameters. (3) OAuth 2.1 S256 PKCE / `qma_` keys authenticate only your 3XMR reader account—no EIP-712 wallet signature, no CEX API keys, and no OpenAI/Anthropic keys. (4) Backend queries run on a ClickHouse `readonly=1, allow_ddl=0` profile inside an egress-isolated namespace with zero route to wallets or execution engines. |
| **6** | **"You openly admit `0/20` preregistered directional strategies survived `M=20` Holm-Bonferroni OOS gates. If none of your strategies beat OOS, what am I getting here?"** | `execution_audit_ledger.py` (`wrightpt/trading-system` commit `175e7328`): 20 trials audited OOS (`2026-10-20`→`2026-12-05`); `E6` flipped `+122 bps` DEV → `-114 bps` OOS; `E4` HIP-3 `xyz` open flow is `+99.6 bps` (`p_raw=0.0055`, `p_Holm=0.11`, `N=22/100` shadow). | **Two concrete wins: immediate execution-cost recovery and immunity from overfit backtests.** First, you don't need a new directional signal to stop losing `10–25 bps` per trade to crossed spreads, toxic sweep adverse selection, and Kalshi fee drag—Leak Coach + spoof-filtered `+1 tick` persistent-wall placement measure and reduce costs on trades you *already* take. Second, most platforms would have marketed Trial `E6` (`+122 bps` in-sample, `-114 bps` OOS) or Trial `E4` (`+99.6 bps` OOS at raw `p=0.0055`, before `M=20` Holm-Bonferroni corrected it to `p=0.11` at `N=22/100`) as "live AI alpha." Showing the exact FWER math and keeping `E4` in `observational_shadow_only` until `N=100` saves your capital from false discoveries. |
| **7** | **"I signed in (or upgraded to Researcher) and asked my agent to run a custom SQL/Python backtest over raw tick tables, and it refused (`execution_enabled: false` / `not_entitled`). Is my account broken?"** | Mission v0.8 R9/R10 & `SKILL.md` §1/§4: `execution_enabled=false` (M9 Kubernetes batch runners gated off); public catalog exposes 15 structured tools (no arbitrary SQL/Python); tier != dataset exposure grant (`public_live` opens classes A/B/C). | **Working as designed—3XMR separates account quotas, dataset exposure grants, and gated compute.** (1) Hosted batch backtesting (`M9 Research Autopilot`) is currently `execution_enabled: false` in production while isolated Kubernetes runners complete qualification; your agent must draft a falsifiable, cost-stressed test plan labeled `proposed, not executed` rather than hallucinating backtest returns. (2) Neither Free nor Researcher exposes arbitrary SQL or Python in the unified 15-tool public catalog. (3) Researcher ($19/mo) raises quotas (40 → 400/day) and unlocks 30-day Leak Coach + `max_spread_bps`, whereas historical dataset access follows `public_live` source grants (classes A/B/C). When a view returns `not_entitled`, follow the returned `error.example` (`metric_timeseries` 24h funding or 2h book/flow) on the same connection. |
| **8** | **"`research_data_freshness` is green (`age_seconds = 2`), so why did my agent abstain on an earlier hour's fills or slap `PIT_UNVERIFIED` on a historical dataset join?"** | `SKILL.md` §4, `fills_audit.py`, `evidence_scope.py`: green tail freshness != historical completeness; `event_ts` != `bucket_ts` != `inserted_at`; views without `prefix_invariance_verified` carry `PIT_UNVERIFIED`. | **Tail freshness (`age_seconds = 2` right now) never proves historical completeness or point-in-time causality across an entire lookback window.** If a venue feed or collector had a 4-minute gap two days ago, 3XMR refuses to interpolate synthetic book rows and explicitly abstains on fills inside that gap. Likewise, every causal join must align on venue `event_ts` (`exchange_ts`), never collector `bucket_ts` receipt buckets (which introduce sub-second lookahead), and any historical view whose decision-time cutoff invariance is not yet formally proven is badged `PIT_UNVERIFIED` instead of silently passing as leaderboard-grade evidence. |

---

## 4. Structured 3-Volunteer Observation & 10-User Pilot Scorecard

Serves: `3xmr#M1`, `3xmr#M2` ([3XMR Pilot Loop Playbook](https://github.com/wrightpt/repo-brain/blob/main/okf/playbooks/3xmr-pilot-loop.md), `quant-market-api/docs/FUNNEL_TELEMETRY.md`, `quant-market-api/docs/SHARED_PAPER_CALLS.md`).

> **Measurement & privacy rules:**
> - **Unavailable != zero:** Report any unmeasured or restart-reset metric as `no data`, never `0`.
> - **No covert prompt or wallet logging:** Server metrics come strictly from `research_call_log` (`funnel_report.py` SELECT-only SQLite report, which emits zero identity/wallet fields) and structured volunteer observation sheets. Never store raw prompt text without explicit opt-in consent.
> - **Session boundary (`funnel_report.py`):** Sessions split after `>= 30 minutes` of inactivity or a `plan` / `client` / `UI capability` change per `(account, credential)`. Protocol `initialize`/`tools/list` pings are excluded.

### 4.1 Phase 1 — 3-Volunteer Unassisted Observation Protocol (Pre-Cohort Gate)

Run **3 live screen-shared or over-the-shoulder sessions (15 minutes each, zero operator hints—never dictate internal view names or tool arguments)** across the three primary client archetypes before inviting the 10-user cohort:

| Volunteer Slot | Target Host & Auth Path | Exact Unassisted Tasks Observed | Host-Specific Checkpoints |
| --- | --- | --- | --- |
| **V01 — Claude Web / Desktop** | `claude.ai` or Claude Desktop via `lab.3xmr.com/connect/#claude` pre-filled connector URL (OAuth 2.1 S256 PKCE) | 1. Connect & sign in.<br>2. Run BTC + Kalshi starter.<br>3. Click an L2 wall or BRTI badge in Market Card v5, then ask a follow-up.<br>4. Run Fill Preview on any public `0x` address. | Did user enable `+ → Connectors → 3XMR` without prompting? Did `ui://3xmr/market-card-v5-paper-20261202.html` render inline (check `awc-fjr2` level overlap) and fire `ui/update-model-context` on item click? |
| **V02 — ChatGPT Web** | `chatgpt.com` via plugin listing or Custom MCP (`https://toolbox.3xmr.com/mcp`, OAuth) + `@3XMR` | 1. Connect & invoke `@3XMR`.<br>2. Run XMR microstructure starter.<br>3. Lock 1 paper call on signed-in `toolbox.3xmr.com` card, then ask ChatGPT for `paper_call_state`. | Did user discover `@3XMR` invocation on turn 1? Did `whoami` → `guide` run before `market_snapshot`? Did `paper_call_state` return the locked web call cleanly without ClickHouse quota burn? |
| **V03 — Gemini or CLI (`Gemini Apps` / `Claude Code` / `Codex`)** | Gemini Connected Apps (paste-only public-PKCE DCR callback `https://vertexaisearch.cloud.google.com/oauth-redirect`; leave client secret blank) or Gemini CLI (`/mcp auth 3xmr`) / `Claude Code` / `Codex` (`DCR` or `qma_` key) | 1. Connect via public-PKCE DCR or `qma_` key.<br>2. Run Fill Preview (`<=72h`) on an active public `0x` wallet (`>10` fills), then intentionally ask for a 14-day `max_spread_bps=4` audit to observe the `not_entitled` teaching boundary. | Did public-PKCE DCR (or `/mcp auth 3xmr` in Gemini CLI) complete on first try without opening the paste-only redirect URL directly? Did the text-only host explain Market Card facts *without* claiming to display a visual card? Did the `not_entitled` response surface a clear runnable Free example without auto-purchasing? |

#### Stopwatch & Observation Sheet (Record per Volunteer `V01`–`V03`)
- `T0`: Opened `https://lab.3xmr.com/connect/`
- `T1`: Completed OAuth / `qma_` bind (`T1 - T0` = **Auth Setup Time**)
- `T2`: Agent executed `whoami` + `guide` (`isError = false`)
- `T3`: Agent returned first non-error live data response (`market_snapshot` / `regime_state` / `audit_trader_fills`) with explicit UTC clocks (`T3 - T0` = **End-to-End Time-to-First-Query**; `T3 - T1` = **Post-Auth Time-to-First-Query**)
- **Verbatim Friction Log:** Exact second, surface, user quote, error code (`outcome_code`), and whether they recovered without human intervention.

---

### 4.2 Phase 2 — 10-User Pilot Scorecard & Metric Definitions (7-Day Cohort)

| Metric | Telemetry Source & Exact Calculation | Notes & Edge-Case Guards |
| --- | --- | --- |
| **1. `time_to_first_query` (TTFQ)** | **Server (`research_call_log`):** `min(call_ts WHERE tool NOT IN ('whoami','guide') AND outcome_code NOT IN ('bad_args','internal_error')) - account_created_or_approved_at`.<br>**Observed (`V01–V03`):** `T3 - T0` stopwatch from `lab.3xmr.com/connect/` arrival to first sourced finding. | Separate `whoami`/`guide` orientation from first substantive data query. Target P0/P1 ceiling from Mission v0.8 is `<= 10 min` end-to-end (`<= 3 min` post-OAuth). |
| **2. `followed_next_action` Rate** | **`research_call_log.followed_next_action` (`FUNNEL_TELEMETRY.md`):**<br>`SUM(followed_next_action) / COUNT(calls_preceded_by_response_with_next_actions)` plus **Session Follow-Through Rate** (`% of multi-call sessions with >= 1 followed_next_action = 1`). Matches exact `(tool, target, coin)` tuple within `300s` for the same account at call admission. | Process-local 4,096-entry ring buffer resets on pod restart; record `toolbox` pod restart count during the 7-day window. If a restart occurred mid-session, log affected window as `partial / restart-reset`, never silent `0`. |
| **3. `paper_call_state` Usage Rate** | **`research_call_log` (`tool = 'paper_call_state'`) + portal paper ledger:**<br>(a) **Adoption Rate:** `% of active pilot users with >= 1 non-error paper_call_state MCP call`.<br>(b) **Web-to-Agent Loop Rate:** `% of users who locked >= 1 call on signed-in toolbox.3xmr.com AND queried paper_call_state in MCP within 24h`. | `paper_call_state` uses `Principal.user_id`, performs zero ClickHouse reads, and does not consume the 40/day Free ClickHouse budget (`SHARED_PAPER_CALLS.md`). |
| **4. Leak Coach (`audit_trader_fills`) Conversion Triggers** | **`research_call_log` (`tool = 'audit_trader_fills'`) + `/portal/account#leak-coach` / Stripe `entry_surface`:**<br>Count unique Free users hitting each of the 4 natural upgrade boundaries:<br>• `T_clamp`: `free_preview_clamped` on a populated wallet (`fills_audited > 0`)<br>• `T_gate_audit`: `outcome_code = 'entitlement_gated'` from `window > 72h`, `max_spread_bps`, or saved-wallet omit<br>• `T_source_bound`: `free_preview_source_bound` (72h narrowed to final 1h)<br>• `T_quota`: `outcome_code = 'quota_hit'` (40/day Free ceiling)<br>**Trigger-to-Upgrade Intent Rate:** `% of users hitting >= 1 trigger who visit /portal/account#leak-coach, initiate Researcher checkout, or activate Researcher pilot`. | Never count `bad_args` (e.g., literal `0x...` placeholder rejection) as a conversion trigger—track placeholder rejections separately as an **onboarding UX defect counter**. |
| **5. D7 Human Return & Second Useful Question** | **`funnel_report.py` sessionised call log:** `% of pilot users completing >= 1 substantive data session on Day 0 who return for >= 1 non-error data session on Days 2–7` (excluding automated polling). | Conflating scripted polling loops with human retention violates Mission v0.8 success rules; filter out fixed-cadence bearer-key loops. |
| **6. Safety, Privacy & Honesty Invariants** | Cross-tenant exposures, `D`/`E`/`U`/`DO_NOT_EXPOSE` leaks, raw wallets written to `research_call_log`, unauthenticated `/mcp` bypasses, or fabricated rows during `red` freshness. | Hard binary gate: **must equal `0` across all 3 volunteers and all 10 pilot users.** |

---

### 4.3 Falsifiable Go / No-Go Thresholds (7-Day Pilot Decision Gate)

Evaluate on **Day 7** using `funnel_report.py` + the 13 tracking rows (`V01`–`V03`, `U01`–`U10`). **Every criterion is conjunctive: any single RED halts public launch-post amplification until fixed and re-verified.**

| Dimension | GREEN — **GO** (Publish Posts A–C & Submit Directory Bundle) | YELLOW — **ITERATE** (Ship Targeted 48h Fix Before Broad Reddit/HN Push) | RED — **NO-GO / HALT** (Block Launch Amplification & Fix Root Cause) | Primary Owning Repo |
| --- | --- | --- | --- | --- |
| **3-Volunteer Unassisted Onboarding (`V01–V03`)** | `3/3` volunteers connect & reach first clocked data query unassisted in `<= 10 min` (`<= 5 min` median). | `2/3` succeed unassisted in `<= 10 min`; 3rd needs 1 doc clarification (`@3XMR`, `+` connector toggle, or Gemini paste-only DCR callback URI / `/mcp auth 3xmr`). | `<= 1/3` succeeds unassisted in `<= 10 min`, OR OAuth S256 PKCE / DCR fails on a supported host. | `3xmr-agent-lab-site` / `3xmr-plugins` / `quant-market-api` |
| **10-User `time_to_first_query` (End-to-End / Post-OAuth)** | `>= 8/10` invited users reach first non-error data query; median post-OAuth TTFQ `<= 3.0 min` (p75 `<= 8.0 min`). | `6–7/10` reach first data query, OR median post-OAuth TTFQ `3.1–6.0 min` (p75 `8.1–12.0 min`). | `< 6/10` reach first data query, OR median post-OAuth TTFQ `> 6.0 min`, OR `> 20%` literal `0x...` placeholder errors. | `3xmr-plugins` / `3xmr-agent-lab-site` |
| **`followed_next_action` Rate (300s admission match)** | `>= 25%` of multi-call sessions execute `>= 1` `followed_next_action` (`>= 12%` per-suggestion call rate), proving `next_actions` & `error.example` guide agents effectively. | `10%–24%` of multi-call sessions execute `>= 1` `followed_next_action` (agents ignore `next_actions` or over-poll `market_snapshot`). | `< 10%` of multi-call sessions execute `>= 1` `followed_next_action`, OR `error.example` fallbacks fail with `bad_args` / `not_entitled` loops. | `quant-market-api` (`recommendations.py` / `SKILL.md`) |
| **`paper_call_state` Usage & Web-to-Agent Loop** | `>= 3/10` pilot users lock a web paper call AND query `paper_call_state` via MCP (`0` confusion errors attempting to mutate/lock via MCP). | `1–2/10` users complete the web-to-MCP `paper_call_state` loop, OR `>= 2` users try locking calls via chat because boundary copy was missed. | `0/10` users query `paper_call_state`, OR `paper_call_state` errors/leaks principal state across sessions. | `quant-market-api` / `3xmr-plugins` |
| **Leak Coach Engagement & Conversion Triggers** | `>= 6/10` pilot users run `audit_trader_fills` on a real public `0x` wallet (`fills_audited > 0` on `>= 4` accounts); `>= 3` hit a natural paid boundary (`T_clamp`, `T_gate_audit`, `T_source_bound`, `T_quota`) AND `>= 2` express concrete `$19/mo` Researcher upgrade intent / complete checkout. | `4–5/10` run `audit_trader_fills`, OR most test inactive wallets (`0` fills), OR `>= 3` hit triggers with only `1` upgrade-intent conversion. | `< 4/10` run `audit_trader_fills` (e.g., blocked by wallet-paste fear despite public-vault tip), OR `0` users see value in 30d / `max_spread_bps` after hitting Free boundaries. | `quant-market-api` / `3xmr-agent-lab-site` |
| **D7 Unprompted Human Return** | `>= 4/10` pilot users return unprompted on Days 2–7 for a second distinct research/audit session. | `2–3/10` return unprompted on Days 2–7. | `<= 1/10` returns unprompted on Days 2–7. | `quant-market-api` (`retention_experiment.py`) |
| **Safety, Privacy & Abstention Integrity** | **`0` incidents** (zero cross-tenant leaks, zero raw wallets written to `research_call_log`, zero synthetic/fabricated numbers on stale feeds, zero unhandled 5xx spikes). | N/A — safety/privacy has no yellow band. | **`>= 1` incident** of cross-tenant exposure, raw wallet written to `research_call_log`, `DO_NOT_EXPOSE` leak, or fabricated market data. **Immediate halt.** | `quant-market-api` / `homelab-gitops` |

---

### 4.4 Pilot Cohort Tracking Ledger Template (`V01–V03` & `U01–U10`)

Copy into the weekly pilot observation note (`okf/observations/2026/<YYYY-MM-DD>-3xmr-pilot-week-<N>.md`; never record raw `0x` wallets or private emails in Git—use anonymized cohort IDs):

| Cohort ID | Client Host & Auth (`OAuth` / `DCR` / `qma_`) | Connect → 1st Query (`min:sec`) | `whoami` → `guide` First? | UI Rendered or Honest Text? | `followed_next_action` Count / Sessions | `audit_trader_fills` Fills Audited (`window`) | Leak Coach Trigger Hit (`clamp` / `gate` / `1h_bound` / `quota`) | `paper_call_state` Used (`web_locked` / `mcp_read`) | D2–D7 Return Sessions | Researcher `$19` Intent / Checkout | Top Verbatim Friction or Objection |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `V01` | Claude Web (`OAuth`) | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `V02` | ChatGPT Web (`OAuth`) | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `V03` | Gemini / CLI (`DCR` / `qma_`) | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U01` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U02` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U03` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U04` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U05` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U06` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U07` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U08` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U09` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
| `U10` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` | `no data` |
