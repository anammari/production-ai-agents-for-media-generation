# Homework 1 — Scoping Answers

Module 1: GPU Media Worker. Personal answers to the homework questions, in progress.

- Question 1: An Easter Kids Gift Card (religious/spiritual, not Easter bunnies). Chosen to emphasize the Resurrection of Jesus to kids.
- Question 2: Sana, on L40S preemptible
- Question 3: Image
- Question 4: Endpoint
- Question 5: L40S (preemptible)
- Question 6: 3.97 s (median of 10, from runs/hw1-bella/metrics.json)
- Question 7: ~$0.0009 per asset at N=1000 (~$0.87 for 1000 assets, compute only). Method (lesson 05): F = startup+model-load measured from endpoint create (13:04:20Z) -> first /v1/models 200 (13:07:46Z) = 206 s, x $0.7492/h (L40S preemptible) = $0.043; marginal c = 3.97 s x $0.0002081/s = $0.00083. N=1000: F/1000 + c = $0.00087. Excludes disk (negligible), warm-up already in median. Endpoint reports no load split, so startup+load treated as one fixed cost.
- ~~Question 8~~ and ~~Question 9~~ REMOVED upstream (commit 15f28ca): benchmark/API-comparison questions are gone. HW1 now has only Q1-Q7; Q7 = projected cost per asset at N = 1000.

## Run scoping (not part of the submission)

- Account status: Nebius account created. Payment details NOT added (as of 2026-11-19). Builder Program promo code: RECEIVED and claimed in the Billing page (reported by user 2026-11-26); $25 AI Cloud promo credit applied. Balance not independently verified — no CLI/API path exposes it; confirm on console.nebius.com/billing.
- User says course developers added Tavily credits to their account and wants to use them instead of a bank card.
  - Tavily credits verified 2026-11-19 via /usage with the user's API key (stored in gitignored `code/.env`): plan "Researcher", 5/1000 credits used, no pay-as-you-go balance (paygo_limit null).
  - Tavily credits pay for the Tavily search API only. They cannot be applied to Nebius GPU billing. Module 1 GPU work (Endpoint/DevLab/Job) requires a Nebius account with payment details.
- Promo code applied 2026-11-26. GPU run unblocked: user confirms AI Cloud dashboard shows $25 balance added (2026-11-26). Projects: default-project-eu-north1 (project-e00mfrv5pr00mvwt1g0pfk).
- Nebius tooling installed 2026-11-26: Nebius CLI 0.12.309 at ~/.nebius/bin (profile "Ahmad", tenant tenant-e00p0p47f3eyhvkc7m, projects incl. eu-north1 `project-e00mfrv5pr00mvwt1g0pfk`). Nebius MCP server configured for Claude Code, Codex, Copilot, OpenCode + DSH bundle `@local/nebius-mcp` (SAFE_MODE=true). Verified over stdio: serverInfo "Nebius MCP Server 1.30.0", tools: nebius_profiles, nebius_available_services, nebius_cli_help, nebius_cli_execute. Nebius Agent Skills installed globally (claude-code, codex, github-copilot, opencode). NOTE: no CLI/MCP command exists to read account balance — console only (console.nebius.com/billing).
- Nebius Token Factory: $25 promo applied (user-reported 2026-11-26). Key verified working same day: GET /v1/models -> 200 (1 model: deepseek-ai/DeepSeek-V4.1-Flash-1017-fast); POST /v1/chat/completions -> HTTP 200, usage reported. Token Factory credit is LLM-inference credit; it does NOT pay for Serverless AI GPU workloads (Endpoints/Jobs/DevLabs), which are billed separately (needs the other $25 AI Cloud promo + payment details on the AI Cloud account).
- Local env ready 2026-11-26: `uv sync --extra notebooks` OK (Python env in .venv). JupyterLab 2.21.1 launched via `uv run jupyter lab`, serving repo root on localhost:8888 (token in terminal output; background job bash-349d320f1c7c4d4c).
- HW1 creative decisions (2026-11-26): 10 printable diorama sheets, vertical A4, all featuring Bella (8, long brown hair, brown eyes, fair skin, slim build). Storybook watercolor, cut-out layers with thin white borders, empty-tomb / cross / lamb / candles motifs; no text in images (Sana can't render text reliably). HW instruction basis: "ten variations of your idea". Format: generate square with Sana (512x512), compose/crop to A4 portrait afterwards (course card pattern), same as course 1024x1224 card from square illustration.
- Generation settings (approved 2026-11-26): Sana defaults — 512x512, 20 steps, guidance 4.5, seed 7 for all 10, one startup, one model load, ten generations (per HW1 "10 assets in one run"). Prompts: bella_prompts.md (approved).
- Output location (approved 2026-11-26): runs/hw1-bella/ in repo root (gitignored). PNGs + metrics.json; A4 composition later.
- Spend plan (approved 2026-11-26): $25 AI Cloud credit split: HW1 <= $3 (image-only), HW2 <= $7, HW3 <= $10, reserve $5. Card top-up $25 (if also in AI Cloud balance) is unallocated buffer.
- Spend guard (approved): stop the Endpoint the moment the 10 generations finish; if anything looks stuck, stop first, investigate second. Ten-second-per-second billing while RUNNING.
- Sharing: will post to #course-ai-mediagen Slack only (not LinkedIn). Draft post text still needed for submission (post link required).
- HW1 run EXECUTED 2026-11-27 (local): Sana Endpoint `aiendpoint-e00rgxaqh5bhxcewp5` on L40S preemptible (eu-north1), created ~13:04Z, deleted nothing — stopped after run. 10/10 images OK, median 3.97s/image, total 43.2s, settings 512x512 / 20 steps / seed 7. Outputs: runs/hw1-bella/bella-01..10-*.png + metrics.json + generate.py. Startup-to-ready ~3-4 min (weights ~9.7GB). Estimated cost well under $0.50 of the $3 cap. Endpoint state now: STOPPED; no jobs running. Token in gitignored code/.env.

Upstream sync 2026-11-27: fork rebased onto latest main (course updated Nov 2026: hardened homework manifests, N=1000 question reworded, lessons renumbered/renamed). Note: 01b-consistency.md is now 01-consistency.md upstream. Benchmark questions removed — do NOT prepare an API benchmark for submission.
