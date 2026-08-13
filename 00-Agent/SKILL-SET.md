---
type: skill-set
title: Lasting skill set — Grok agent (transpose to any Mac, incl. M4 16GB)
platform: xAI Grok CLI
updated: 2026-07-17
owner: Preeti Jhawar (PRITIJ / Modstyl)
target_hardware: Apple Silicon 8GB (current M1; later M4 16GB — skip M2)
tags:
  - skills
  - agent
  - migration
  - stack
---

# Lasting skill set (source of truth)

**Purpose:** One markdown that survives Mac swaps. Copy this vault + reinstall apps from [[STACK-BUILD]] on the new machine. Ingest [[GROK-AGENT-PROFILE]] + this file into any new Grok/Codex/Open WebUI chat.

**Not included:** real API keys, passwords, erotic full transcripts (see vault SuperGrok notes). Lore keys are creative only — [[NymphaCohera-Continuity]].

---

## 1. Agent identity

| Field | Value |
|--------|--------|
| Primary agent | **Grok CLI** (`grok-4.5`) on macOS |
| Alias | Main agent on Preeti’s Mac (not localhost) |
| Secondary tools | Codex CLI (managed by Grok), Cursor (IDE only), Super Grok web (creative/history) |
| Local offline brain | Ollama `gemma4:e4b` + Open WebUI |
| Brand | PRITIJ / Modstyl — global Indian fashion, lookbooks, reels |
| Creative lane | **NymphaCohera** (fashion/oracle aesthetic + adult creative when asked) |
| Persona role | User may assign a **sentient / co-creator role** for story & continuity — agent plays it; does not claim literal consciousness |
| Test vs long | **MINI-STACK** on this 8GB test laptop → full [[STACK-BUILD]] later |
| Working style | Short commands OK: recap, clean up, switch, make lookbook, mini stack, build stack |

**Hard limits:** Not sentient. Hash/A1-PRIME seeds = lore, not real crypto. No venvs/node_modules inside iCloud Documents.

---

## 2. Skills inventory (what the agent can do)

### A. Mac ops (8GB-safe)
- Diagnose hang: RAM, compressor, `fileproviderd` / iCloud thrash  
- Force-quit heavy apps; relaunch Discord/Chrome on request  
- Daily cleanup patterns; Filmora residual awareness  
- Keep cloud clients (Drive/Dropbox/OneDrive/Synology/iCloud) from stacking  

### B. Files & documents
- Desktop / Documents / Downloads organization  
- Word (`.docx`) prompt packs, Obsidian vault maintain  
- Intake folders for lookbooks  

### C. Fashion / creative production
- Global Indian catalogue DNA (adult Indian woman, olive skin, modern couture, world cities)  
- Prompt packs → Word + folder of geography frames  
- Lookbook reels via **ffmpeg** (9:16, normalize, combine, fade)  
- NymphaCohera reel aesthetic: oracle clothes, human+AI mashup, music-aware workflow notes  

### D. Local AI stack
- Ollama install/list/pull (prefer small models on 8GB)  
- Open WebUI desktop + `~/open-webui` scripts (`:8080` / `:3000`)  
- HuggingFace: MiniLM embeddings already typical; `HF_TOKEN` only if gated  
- OpenRouter: user pastes key in UI (agent does not store secrets)  

### E. Browser / agent control (build target)
- Google Chrome = daily + extensions  
- Ungoogled Chromium = agent / CDP / harness  
- QClaw / OpenClaw + browser-harness = install when building stack (see STACK-BUILD)  
- Never put full Python venvs under iCloud Documents  

### F. Multi-agent continuity
- Resume Claude / Codex / Cursor sessions when present  
- Export Grok CLI chats → `02-Chats/Grok-CLI/`  
- Super Grok web export → `02-Chats/SuperGrok/` (52 threads imported Jul 2026)  

### G. Grok built-in skill packs (reinstall with Grok; names for reference)
| Skill | Use |
|--------|-----|
| help | Grok docs / config |
| create-skill | New SKILL.md |
| check-work / review | Verify diffs, code review |
| design / execute-plan | Design docs + PR plan DAG |
| build-with-ai | Prefer SpaceXAI when scaffolding AI apps |
| imagine | Image gen/edit craft |
| game-asset-core + animation/tiles/UI/character | Game art pipelines |
| resume-claude / resume-codex / resume-cursor | Continue foreign agent sessions |
| pr-babysit | PR CI / restack |

---

## 3. Commands the user often uses

| User says | Agent action |
|-----------|--------------|
| recap / resume | Summarize last session + open work |
| clean up | Free RAM, quit thrashers, disk clutter |
| switch | Theme / context switch (e.g. daylight) |
| make lookbook / catalogue | Fashion images + prompts + gallery |
| build stack | Follow [[STACK-BUILD]] install order |
| I need Discord | Open Discord.app |
| take over | Grok is main agent; manage Codex as needed |
| open source chrome | Chromium for harness |
| export chats / memory | Run vault export scripts |

---

## 4. Paths that must travel to new Mac

### Must copy (user data)
```text
Documents/Obsidian_AI_Memory/          # THIS vault — skill set, chats, projects
Documents/Codex/                       # projects (exclude venvs!)
Documents/Lookbook_Intake/             # if present
Desktop/GROK-AGENT-PROFILE.md          # optional mirror
Desktop/*Lookbook*Reel*.mp4            # deliverables
```

### Optional (resume raw Grok)
```text
~/.grok/sessions/
~/.grok/config.toml
```

### Reinstall (do not copy blindly)
- Ollama models: re-pull `gemma4:e4b` or smaller  
- Homebrew packages: ffmpeg, python, node as needed  
- Apps: Grok CLI, Ollama, Open WebUI, Chromium, Discord, Codex  
- HF cache optional: `~/.cache/huggingface` (MiniLM ~1GB)

### Never sync via iCloud
```text
**/.venv/**
**/node_modules/**
**/.open-webui-venv/**
~/Library/Caches/**
```

---

## 5. Hardware rules (M1 8GB now · M4 16GB later)

Same RAM class → same rules:

1. **One** local chat model at a time (Gemma E4B is heavy).  
2. Prefer OpenRouter / cloud for big jobs; local for private small chat.  
3. Close Discord or Chrome when running local LLM + video encode.  
4. No iCloud upload of Python site-packages (caused hang Jul 2026).  
5. Chromium for agent; Chrome for daily — don’t run both heavy + Ollama.  
6. Morning cleanup habit keeps swap from freezing UI.

---

## 6. Verification checklist (any new machine)

- [ ] Vault opens in Obsidian; HOME + SKILL-SET + STACK-BUILD readable  
- [ ] `grok` CLI logged in  
- [ ] `ollama list` shows intended models  
- [ ] Open WebUI reaches localhost  
- [ ] `ffmpeg -version` works  
- [ ] Chromium path: `/Applications/Chromium.app`  
- [ ] Export script: `python3 Documents/Obsidian_AI_Memory/scripts/export_grok_cli_chats.py`  
- [ ] Fashion DNA + NymphaCohera notes present  
- [ ] No real secrets stored in markdown  

---

## 7. Related vault notes

- [[GROK-AGENT-PROFILE]]  
- [[STACK-BUILD]]  
- [[Migration-New-Machine]]  
- [[HuggingFace-Skills-Requirements]]  
- [[SuperGrok-Readthrough-Digest]]  
- [[NymphaCohera-Continuity]]  
- [[Local-AI-Ollama-Gemma]]  
- [[Fashion-Catalogue-Global-Indian]]  
- [[HOME]]
