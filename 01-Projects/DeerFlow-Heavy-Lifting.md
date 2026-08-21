---
type: project
title: DeerFlow — heavy lifting harness
updated: 2026-07-18
tags: [deerflow, openclaw, hermes, stack, openrouter]
status: installed-local
---

# DeerFlow + agent roles

## Roles (this Mac)

| Agent | Job | When to use |
|-------|-----|-------------|
| **Grok CLI** | Primary coding / stack / fashion / vault | Day-to-day |
| **Hermes** | Secondary agent · skills · Tolaria MCP · browse-sh | Ops, skills, dual memory |
| **OpenClaw** | Subagent / channels / pauseable gateway | Phone remote, social path — **can pause** |
| **DeerFlow** | **Heavy lifting** — long multi-step research, code, reports, sub-agents, sandbox | Jobs that take minutes–hours |
| ~~Local Gemma (Ollama)~~ | **Dropped** | Cloud OpenRouter instead |

## Paths

- Repo: `~/Desktop/Grok-Agent/deer-flow`
- Config: `config.yaml` + `.env` (OpenRouter key)
- Models (OpenRouter free, no local Gemma):
  - `openrouter-hy3` → `tencent/hy3:free` **(default pick)**
  - `openrouter-nemotron-nano` → `nvidia/nemotron-3-nano-30b-a3b:free`
  - `openrouter-gemma4` → **cloud** `google/gemma-4-31b-it:free` only (not Ollama)

## Launch DeerFlow (local)

```bash
export PATH="$(npm prefix -g)/bin:$HOME/.local/bin:/opt/homebrew/bin:$PATH"
cd ~/Desktop/Grok-Agent/deer-flow
make doctor   # optional
make dev      # UI → http://localhost:2026
# stop: make stop
```

No Docker on this Mac yet → local sandbox (`LocalSandboxProvider`). Full AIO sandbox needs Docker later (better on M4 16GB).

## OpenClaw pause / resume

```bash
export PATH="$HOME/.local/bin:$PATH"
openclaw gateway status
openclaw gateway stop     # pause
openclaw gateway start    # resume
# or uninstall daemon later if needed
```

Hermes can migrate OpenClaw settings later: `hermes claw migrate`.

## Gemma cleanup

- Removed Ollama model `gemma4:e4b` (~9.6 GB) to free RAM/disk for Hermes + DeerFlow + OpenClaw.
- Kept `all-minilm` (embeddings, tiny).
- Prefer OpenRouter free models for all heavy agent loops.

## 8GB caution

DeerFlow + Hermes + OpenClaw gateway **together** is tight on M1 8GB.  
Pattern: **one heavy process at a time** — pause OpenClaw gateway when running DeerFlow long jobs.
