---
title: DeerFlow setup (official bytedance/deer-flow)
updated: 2026-07-18
status: running
tags: [agent, deerflow, research, superagent, local-dev]
---

# DeerFlow — official `bytedance/deer-flow`

Long-horizon **SuperAgent harness** (LangGraph). Researches, codes, creates; sandboxes + memory + skills + subagents. Multi-agent deep-research workflow.

> **Naming:** official repo is `bytedance/deer-flow` (HYPHEN). "DeerFlow 2.0" = community FORKS (e.g. `stophobia/deerflow2.0-enhanced`), NOT official. The official harness package is `deerflow-harness==2.1.0` (so upstream IS on a 2.x line; forks just brand it "2.0").

## Location
`~/Desktop/Grok-Agent/deer-flow` (already cloned; origin = `https://github.com/bytedance/deer-flow.git`)

## CRITICAL: do NOT use `make dev` (reload loop on macOS)
`make dev` launches uvicorn with `--reload`, which churns in a **startup-complete → shutting-down → restart** loop on this Mac (first-boot writes deerflow.db / .env state → reload watcher triggers). Symptom: UI :2026 returns 200 but `/api/models` is empty/stuck.

**Fix — run the 3 services directly WITHOUT the reload flag:**
```bash
cd ~/Desktop/Grok-Agent/deer-flow/backend
PYTHONPATH=. DEER_FLOW_AUTH_DISABLED=1 uv run uvicorn app.gateway.app:app --host 0.0.0.0 --port 8001 > ../logs/gateway.log 2>&1 &
cd ~/Desktop/Grok-Agent/deer-flow/frontend
pnpm dev > ../logs/frontend.log 2>&1 &
cd ~/Desktop/Grok-Agent/deer-flow
nginx -g 'daemon off;' -c "$PWD/docker/nginx/nginx.local.conf" -p "$PWD" > logs/nginx.log 2>&1 &
```
Note: this uvicorn build rejects `--no-reload` too — just **omit the flag** (reload is off by default). Stop with `make stop` (kills all 3).

Verified stable 2026-07-18: `:2026`→200 (title "DeerFlow"), `:8001`→`/api/models` 200 with both models, `:3000`→200.

## Critical setup facts (don't rediscover these on the new Mac)
1. **`make install` is NOT enough** — the harness package isn't linked into the venv. Fix:
   ```bash
   cd ~/Desktop/Grok-Agent/deer-flow/backend
   uv pip install -e packages/harness      # resolves ModuleNotFoundError: No module named 'deerflow'
   ```
   (venv has no pip; use `uv pip install -e`, not `pip install -e`.)
2. **Gateway 401 `not_authenticated`** until you set, in `deer-flow/.env`:
   ```
   DEER_FLOW_AUTH_DISABLED=1
   ```
   Safe on a single-user Mac. Without it, every API call returns `{"detail":{"code":"not_authenticated"}}`.
3. No Docker = no container sandbox. DeerFlow runs with local sandbox provider (fine for dev).

## Models (already wired to OpenRouter in `config.yaml`)
- `openrouter-hy3` → `tencent/hy3:free` (Tencent HY3, default)
- `openrouter-nemotron-nano` → `nvidia/nemotron-3-nano-30b-a3b:free`
- Reads `$OPENROUTER_API_KEY` from `deer-flow/.env` (already present).

## Verification done (2026-07-18)
- `make check` passed (uv 0.11, pnpm 11, node 22, nginx 1.31).
- `make install` completed.
- `make dev` up: `:2026`→200, `:3006`... (frontend 200), Gateway healthy.
- `/api/models` via `:2026` returns both OpenRouter models. ✅

## Caveats
- **8 GB M1 is tight** — DeerFlow alone wants ~8 GB. Swap/stall likely if Chrome + Discord + Ollama also heavy. This is the M4 16 GB case.
- 4th agent alongside Grok + Hermes (+ Tolaria = vault, not an agent). Overlaps Grok/Hermes for research; use when you want its deep-research multi-agent flow.
- End-to-end chat query NOT browser-tested (needs human in UI). API + models + UI confirmed healthy.

## Related
- [[Hermes-Takeover]] — agent/test-lab build log
- [[STACK-BUILD]] — full stack plan
- [[SKILL-SET]] — cross-Mac transpose target (M4 16 GB)
