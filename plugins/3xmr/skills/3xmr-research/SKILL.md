---
name: 3xmr-research
description: Research a market or trading idea with 3XMR. Start with whoami then guide to verify account access, live capabilities and entitled views; use Market Card v5 facts, fill audits, private paper-call state and historical research only when advertised for this caller.
---

# Working with 3XMR Research

The authenticated gateway at `https://toolbox.3xmr.com/mcp` is the source of
truth for what is live. Naming a tool in this skill does not make it available.
This workflow follows Mission v0.8 and the server-truth gate introduced in
the agent-context skill update.

## 1. Server-truth gate: `whoami` → `guide`

1. Call `whoami` first. Read account status, entitlements, quotas and `live`
   flags, especially `source_kind`, `clickhouse_live` and `execution_enabled`.
   If sign-in or access is missing, direct the user to
   https://toolbox.3xmr.com/portal/account and the client's normal reconnect
   flow. Use only providers currently enabled there. Never retry a refused
   credential in a loop, substitute another identity or invent observations.
2. Call `guide` next. Follow its current `start`, `data` and `research_here`
   guidance together with the tool list advertised on this connection.
   Server descriptions and schemas determine arguments, bounds, venues,
   dates and which capabilities are available to this caller.
3. Use only tools present in that list and data granted to this account.
   `not_entitled`, `not_in_catalog`, unavailable data and disabled compute
   are boundaries, never invitations to use a different endpoint or identity.
   State what remains available and continue within it.
4. A missing dispatcher is expected when execution is disabled. Do not offer
   an `explore.*` queue, promise that jobs will run later, or infer execution
   from a runner name. Preserve `nothing_planned_is_live`.

## 2. Live market facts and Market Card v5

- For a current market question, call `market_snapshot` for the requested
  coin, then `regime_state` if advertised. The former supplies sourced market
  facts and the Market Card v5 resource; the latter supplies deterministic
  regime/setup verdicts and levels. Display the card only when the host
  supports MCP Apps. Otherwise explain the returned facts in text.
- Carry forward event time, age, source, missingness, invalidation and any
  pause/unavailable state. A stale or incomplete book/flow observation is not
  a fresh positive setup. Do not replace missing observations with estimates.
- The card may make dated market calls, including fee-aware Kalshi fair odds
  and XMR spot/perp guidance. Preserve its fee and price limits, expiry and
  evidence; never turn a paper call or a historical result into an order or
  a promise of profit.
- Use `liquidity_state`, `flow_state`, `derivatives_state`, `data_coverage`
  and `metric_timeseries` only as needed and advertised. Avoid consuming the
  user's live-call budget through unnecessary polling.

## 3. Fill audits and private paper calls

- `audit_trader_fills` audits a user-supplied public Hyperliquid account's
  fills against causal pre-fill book observations and signed fees. Require
  an actual supplied account; never invent an address. Respect returned
  bounds, source ages, fallback provenance and missing-book abstentions.
  It does not read private balances or positions or place trades.
- `paper_call_state` reads the signed-in account's active and recent paper
  calls. Preserve the call ID, entry/source clocks, horizon, lock, expiry,
  status and evidence. It cannot lock, resolve or change a call; those
  actions belong to the signed-in website. Local browser history is not
  proof of an account-backed call.

## 4. Historical research and optional context discovery

1. Find permitted views with `research_catalog_search` using the user's
   words (`kind='dataset'` or `'view'`).
2. Use `research_discover` for the entitled inventory and individual view
   contracts: columns, clocks, units, caveats and query bounds.
3. Check `research_data_freshness`, then use bounded `research_query` reads.
   Freshness is not historical completeness. A capped or truncated response
   is not a complete population; disclose local calculations and their scope.

The optional `research_sql` / `agent.root` route from the agent-context skill
is **not part of the default public tool set**. Consider it only if the same
authenticated connection explicitly advertises `research_sql` and confirms
entitlement to `agent.root` and the `agent.*` context views. Otherwise use the
structured discovery path above. When enabled, follow the server's current
guarded read-only schema and bounded examples; never bypass refusals, use
arbitrary SQL, request raw/internal schemas, or assume a remembered column,
join recipe or syntax is still valid.

For all paths, distinguish venue event time, collector receipt time and
warehouse write time. A receipt-second bucket is not venue time. Align
causally and bound observation age before joins; no lookahead. Read instrument
normalization and funding intervals before comparisons. If decision-time
availability is not established, label the result `PIT_UNVERIFIED`.

## 5. Budgets, evidence and safety

- Free Live and Researcher are account tiers, not data grants. The storefront
  advertises Free Live with 40 live calls/day and Researcher at $19/month
  with 400/day; current account quotas, enabled watches and checkout state
  come from the server. Obtain explicit consent before new spend or schedules.
- A drafted plan is not an experiment. Submit only when execution is enabled,
  the runner and submission tool are advertised, and the submission fits the
  user's authorized data/compute/time budget. Preserve every trial and failed
  result. Explore runs remain unverified; confirmation needs preregistration,
  frozen inputs, trial counts and an untouched holdout.
- Make hypotheses falsifiable: economic mechanism, entry/exit rules, horizon,
  baseline and a rejection threshold. Stress costs at 8/20/50 bps where
  appropriate, alongside actual venue fees, spread, signed funding, slippage,
  conservative fill assumptions and adverse selection. Resting quotes are
  not proof of fills, and future markouts are diagnostics, not entry inputs.
- Cite venue/instrument, UTC window, clocks, units, provenance, missingness,
  cost assumptions and falsifiers. No synthetic fallback on user-facing paths.
  `clickhouse_live = false` does not imply synthetic rows: report the actual
  source/unavailable reason and stop real-market conclusions without real data.
- Keep research private. Sharing and Open Quant Lab publication require
  explicit opt-in and an available publication path. Do not upload or publish
  a user's research as a side effect. The separate `3xmr-swarm` remains unlisted.
- Never collect customer AI-provider keys, include secrets in queries, expose
  private/internal state, place orders, take custody, sign wallets or move
  funds. Read `guide(topic='logging')` before sending sensitive research text;
  query parameters and operational calls may be logged.
