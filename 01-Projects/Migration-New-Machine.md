---
type: project
title: Migration-New-Machine — M4 16GB (skip M2)
updated: 2026-07-18
target: Apple M4 16GB (preferred). Do NOT buy M2 as intermediate. M5 only if wait ≥6–9 mo is OK.
tags:
  - migration
  - m4
  - m16gb
  - stack
  - vault
---

# Migration → M4 16GB (recommended)

**Goal:** All lasting skill records + stack recipe live in markdown **now**, so the new Mac only reinstalls apps and copies this vault.

## Decision (2026-07-18) — skip M2, prefer M4 16GB over waiting for M5

| Option | Verdict | Why |
|--------|---------|-----|
| **M2 first** then M4/M5 | **No** | Two migrations, resale hassle, still not current; stack already portable via this vault |
| **M4 8GB** | Weak | Same RAM class as M1 8GB → same thrash with Hermes + browser + Chrome + Grok |
| **M4 16GB** | **Yes — go here if moving soon** | Real unlock for dual agents, browser skills, fashion/PDF work; unified memory is the bottleneck not “M-gen” |
| **Wait for M5** | Only if you can stay on M1 8GB 6–9+ months | Specs/prices unknown; if pain is daily, waiting costs more than chip delta |

**Buy order if moving soon:** M4 **16GB** MacBook Air (or Pro if you need ports/fans for long encodes). Storage: **512GB min** if vault + media live on-disk; 256GB only with external SSD discipline.

**What not to do:** Buy used M2 “for a year.” Double Migration-New-Machine work; 8GB M2 is still cramped for this stack.

Source of truth:
1. [[SKILL-SET]] — what the agent can do  
2. [[STACK-BUILD]] — how to install the stack  
3. [[GROK-AGENT-PROFILE]] — who the agent is  
4. This file — copy order and checklist  
5. [[Dual-Memory-Obsidian-Tolaria]] — vault + Tolaria (Hermes-owned MCP)

---

## What transfers as pure files (no reinstall)

Copy entire folder:

```text
Documents/Obsidian_AI_Memory/
```

Contains:
- Agent profile + **lasting skill set**  
- Stack build plan  
- Grok CLI chat exports  
- Super Grok (52 chats) + digest  
- Projects (fashion, local AI, HF, video, cleanup)  
- Import scripts  

Optional extras:
```text
Documents/Codex/          # projects — DELETE any venv/node_modules first
Documents/Lookbook_Intake/
Desktop deliverables (reels, prompt Word docs)
~/.grok/sessions/         # raw resume (optional)
```

---

## What you reinstall (apps / models)

| Item | How |
|------|-----|
| Homebrew + ffmpeg + python | brew |
| Grok CLI | official install + `grok login` |
| Codex CLI | official install |
| Ollama | app/cask → `ollama pull gemma4:e4b` (or smaller) |
| Open WebUI | app or scripts |
| Chromium | brew cask ungoogled/eloston |
| Chrome / Discord | as needed |
| Browser harness + QClaw | follow [[STACK-BUILD]] phases 4–5 |
| Hermes Agent | git/pip install + copy `~/.hermes` secrets carefully (no vault keys) |
| Tolaria.app + tolaria-mcp | brew cask + `wire_hermes_tolaria_mcp.sh` / Grok mcp add |
| OpenRouter key | paste in UI / Hermes `.env` only |

Also re-export before leave: `~/.hermes/memories/`, `~/.hermes/config.yaml` (redact keys), vault already has durable facts.

---

## First hour on M4 16GB

1. Copy `Obsidian_AI_Memory` → Documents  
2. Open Obsidian **and** Tolaria on that folder  
3. Install Homebrew, ffmpeg, Grok, Hermes, login  
4. Paste ingest from GROK-AGENT-PROFILE + dual-memory note  
5. Wire Tolaria MCP (Hermes + Grok); confirm `hermes mcp test tolaria`  
6. OpenRouter → prefer free models (`tencent/hy3:free` / nemotron); keep cloud for heavy  
7. Optional: one small Ollama model only if needed  
8. Do **not** restore old venvs into Documents/iCloud  

---

## Constraints (relaxed vs M1 8GB, still sane)

- **16GB** allows Hermes browser + Grok + Chrome together more often — still avoid “everything open”  
- Prefer cloud models (OpenRouter) for long agent loops; local LLM optional  
- No Python venvs inside iCloud-synced Documents  
- No multi-cloud sync thrash while encoding video  
- Discord optional when RAM is tight on big video jobs

---

## Verify after migrate

```bash
# In Terminal on new Mac
ls ~/Documents/Obsidian_AI_Memory/00-Agent/SKILL-SET.md
python3 ~/Documents/Obsidian_AI_Memory/scripts/export_grok_cli_chats.py
ollama list
ffmpeg -version
ls /Applications/Chromium.app
```

- [ ] SKILL-SET readable  
- [ ] STACK-BUILD checklist started  
- [ ] Fashion catalogue paths found or re-linked  
- [ ] SuperGrok INDEX present  

---

## Related chats / memory

- Super Grok digest: [[SuperGrok-Readthrough-Digest]]  
- NymphaCohera continuity: [[NymphaCohera-Continuity]]  
- Hang root cause (venv in iCloud): noted in STACK-BUILD  
