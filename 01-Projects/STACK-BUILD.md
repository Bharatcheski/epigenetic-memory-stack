---
type: project
title: STACK-BUILD — Local agent + AI stack (8GB Apple Silicon)
updated: 2026-07-18
status: building
hardware: M1 8GB now → transpose to M4 8GB later
tags:
  - stack
  - ollama
  - open-webui
  - chromium
  - qclaw
  - openclaw
  - hermes
  - atomic
  - browser-harness
  - tiktok
  - migration
---

# STACK-BUILD

Master plan to **build** the stack on this Mac and **replay** it on a future **M4 8GB**.

Ingest with: [[SKILL-SET]] · [[GROK-AGENT-PROFILE]] · [[UNFINISHED-TASKS]]

> **This machine is the TEST laptop.**  
> Build **[[MINI-STACK]]** here first → then **long way** (full phases below) on the real/build path.

### Added from Grok share (2026-07-18)

Ingested: [[2026-07-18_OpenClaw-TikTok-Automation-Discussion_2d950316]]  
Share: https://grok.com/share/bGVnYWN5_2d950316-2943-4b77-b8e9-f95feef93984  

**Decision input:** compare **local chat & agent interfaces** for the stack  
**Hermes Agent + OpenClaw + Atomic Bot (Atomic Chat)** — plus **OpenClaw / TikTok automation** as a social path (alongside Postiz).

---

## Target architecture

```text
You (chat / phone / TikTok workflow later)
        │
        ├─ Grok CLI ────────────── main agent (files, shell, fashion, ops, education)
        ├─ Codex CLI ───────────── secondary coder (Grok manages)
        │
        ├─ Local chat UI (pick one later)
        │     Open WebUI ──► Ollama (gemma4:e4b)
        │     Atomic Chat / Atomic Bot (from share comparison)
        │     Hermes Agent (terminal + multi-channel agent)
        │
        ├─ OpenRouter (key) ────── cloud models for Postiz / heavy jobs
        │
        ├─ Chromium ──► Browser harness / CDP     agent hands on browser
        │              (Chrome = daily + extensions)
        │
        ├─ OpenClaw / QClaw ────── messenger remote + PC agent
        │     └─ TikTok / UGC automation path (from share title)
        │
        └─ Postiz (Railway) ────── schedule IG/X/etc. (OpenRouter for AI copy)
```

---

## Component status (2026-07-18, this Mac)

| # | Component | Status | Notes for 8GB |
|---|-----------|--------|----------------|
| 1 | Homebrew + ffmpeg + python3 | ✅ | Reinstall via brew on new Mac |
| 2 | Grok CLI | ✅ | `~/.grok` + login |
| 3 | Codex CLI | ✅ | `/opt/homebrew/bin/codex` |
| 4 | Ollama + `gemma4:e4b` + `all-minilm` | ✅ | E4B heavy — one model at a time |
| 5 | Open WebUI.app `:8080` | ✅ install | Quit when not using on 8GB |
| 6 | `~/open-webui` scripts `:3000` | ✅ scripts | Start only when needed |
| 7 | HF MiniLM cache (~1GB) | ✅ | Token login still ⬜ |
| 8 | Ungoogled Chromium | ✅ | Agent browser path |
| 9 | Google Chrome + extensions | ✅ daily | Manus etc. — user managed |
| 10 | Browser harness | ⬜ not installed | Install when ready |
| 10b | **browse.sh** (Hermes `browse-sh`) | ✅ available via Hermes | Free CLI skills catalog; ~50× token savings; complements harness |
| 11 | **OpenClaw** | ⬜ planned | From share + long-way; TikTok automation path |
| 12 | **Hermes Agent** | ✅ takeover 2026-07-18 | OpenRouter default; keys still needed in ~/.hermes/.env |
| 18 | **Cursor** (IDE) | ✅ adopted 2026-07-19 | Both agents can drive it: Grok `resume-cursor` (Grok skill pack); Hermes via computer_use/terminal. Grok took over a Cursor session 2026-07-05 (project Mac-Cleanup-Chrome). Standing dev environment, not just one-off. |
| 13 | **Atomic Chat / Atomic Bot** | ⬜ evaluate | Local chat UI comparison (share) |
| 14 | QClaw (Tencent) | ⬜ optional | Easier phone→PC; related to OpenClaw family |
| 15 | Postiz + OpenRouter (Railway) | ⬜ | Social schedule + AI captions |
| 16 | Discord | ✅ on demand | Can quit to free RAM |
| 17 | Obsidian AI Memory vault | ✅ | **Transpose this whole folder** |

---

## Install order (fresh M4 8GB or rebuild)

Do **in order**. After each heavy step, quit unused apps.

### Phase 0 — System hygiene
1. Sign into iCloud / Apple ID  
2. **Exclude** from iCloud Documents: any `venv`, `node_modules`, model weights  
3. Install [Homebrew](https://brew.sh)  
```bash
brew install ffmpeg python3 git
```

### Phase 1 — Main agent
```bash
# Install Grok CLI per current xAI docs, then:
grok login
```
Copy vault:
```bash
# From backup / AirDrop / external drive:
# Documents/Obsidian_AI_Memory → same path on new Mac
```
Open Obsidian → open folder as vault → read `00-Agent/SKILL-SET.md`.

### Phase 2 — Local models
```bash
brew install --cask ollama   # or Ollama.app
ollama pull gemma4:e4b       # or smaller if RAM painful
ollama pull all-minilm
```
Optional: install Open WebUI.app; first launch may download MiniLM (~wait, don’t force-quit mid-download).

### Phase 3 — Browsers
```bash
brew install --cask eloston-chromium   # or current ungoogled-chromium cask name
# Chrome from Google if needed
```
Paths to remember:
- Chromium: `/Applications/Chromium.app/Contents/MacOS/Chromium`
- Chrome: daily browsing + extensions

### Phase 4 — Browser harness (when building control)
```bash
# Prefer official docs at install time:
# https://github.com/browser-use/browser-harness
# Point harness CHROME_PATH / executable to Chromium binary above
# Run harness OUTSIDE iCloud Documents (e.g. ~/src/ or ~/Library/Caches/dev/)
```

### Phase 5 — Local chat & agent UIs (from share comparison)
**Do not install all on 8GB at once.** Pick **one** local UI path after mini is stable:

| Option | Role | When |
|--------|------|------|
| Open WebUI | Local chat (already partly installed) | Mini default |
| **Atomic Chat / Atomic Bot** | Local chat + agent-friendly UI (share) | Evaluate vs Open WebUI |
| **Hermes Agent** | Terminal + multi-channel agent (share) | Long-way coding/ops agent |
| **OpenClaw** | Self-hosted personal agent + channels | Long-way; TikTok/automation path |

Decision task: finish reading/completing [[2026-07-18_OpenClaw-TikTok-Automation-Discussion_2d950316]] (paste full share if needed) → choose UI.

### Phase 6 — QClaw / OpenClaw + TikTok path (when ready)
- OpenClaw: https://openclaw.ai / self-host  
- QClaw (easier consumer): https://qclawsg.qq.com/  
- **TikTok / UGC automation** (from share title): use OpenClaw or browser harness + creatives; **Postiz** remains scheduler for multi-platform posts  
- Install only after mini stable; don’t stack Gemma + Discord + Chrome + OpenClaw together on 8GB  

### Phase 7 — Cloud brain + Postiz (user + Railway)
1. https://openrouter.ai/keys → create key  
2. Deploy **Postiz** on Railway → wire OpenRouter for AI captions  
3. Optional: Open WebUI OpenAI-compatible base `https://openrouter.ai/api/v1`  
4. Never commit keys into this vault  
See [[Railway-OpenRouter-Postiz]]

### Phase 8 — Fashion / video / social creatives
```bash
# ffmpeg already installed
# Catalogue: Documents/Codex/2026-07-16/indian-global-fashion-catalogue/
# Reels: Desktop/Grok-Agent/deliverables/reels/
```
- Suno → same folder as video → Grok mux  
- UGC / TikTok-style creatives (share assets pattern) → Postiz or native apps  
- Meta city audiences + small boosts: [[Meta-City-Audiences]] · [[Social-Media-Media-Buying]]

---

## 8GB runtime profiles

| Profile | Running | Stop |
|---------|---------|------|
| **Agent light** | Grok CLI + Terminal | Ollama model unload, Discord optional |
| **Local chat** | Ollama + Open WebUI | Discord, second browser, video encode |
| **Reel encode** | ffmpeg | Local LLM, Discord |
| **Browser agent** | Chromium + harness | Gemma if possible; use OpenRouter instead |
| **Full stack** | Avoid on 8GB — sequential only |

Unload Ollama models when idle:
```bash
# models unload when unused; or restart Ollama.app
curl -s http://127.0.0.1:11434/api/ps
```

---

## Paths map (this machine)

| Role | Path |
|------|------|
| Vault | `~/Documents/Obsidian_AI_Memory/` |
| Open WebUI scripts | `~/open-webui/start-private.sh`, `start.sh` |
| Open WebUI app data | `~/Library/Application Support/open-webui/` |
| Ollama | app + `~/.ollama` |
| HF cache | `~/.cache/huggingface/` |
| Chromium | `/Applications/Chromium.app` |
| Grok home | `~/.grok/` |
| Codex | `~/.codex/` |
| Catalogue | `~/Documents/Codex/2026-07-16/indian-global-fashion-catalogue/` |
| Lookbook reels | `~/Desktop/Grok-Agent/deliverables/reels/` |
| Share ingest (OpenClaw/TikTok) | `02-Chats/SuperGrok/2026-07-18_OpenClaw-TikTok-Automation-Discussion_2d950316.md` |
| **Bad path (fixed)** | Do not recreate venv under `Documents/Codex/.../.open-webui-venv` |

Moved off iCloud (Jul 2026 hang fix):
```text
~/Library/Caches/isolated-venvs/browser-plugin-open-webui-venv
~/Library/Caches/isolated-venvs/browser-plugin-open-webui-data
```

---

## Build checklist (continue on this Mac)

- [x] Vault skill set + stack docs written  
- [x] Ollama models present  
- [x] Chromium installed  
- [x] Super Grok history imported  
- [x] Grok share ingest: OpenClaw / TikTok / local UI comparison (partial)  
- [ ] **Paste full share transcript** into SuperGrok note if more turns needed  
- [ ] **Decide local UI:** Open WebUI vs Atomic Chat vs Hermes (one path on 8GB)  
- [x] **browse.sh** available via Hermes (`--source browse-sh`)  
- [ ] Install browse.sh skills as needed (Instagram, etc.)  
- [ ] Browser harness installed + smoke test on Chromium  
- [ ] OpenClaw install (long-way) + TikTok/UGC automation trial  
- [ ] QClaw optional if phone→PC preferred over raw OpenClaw  
- [ ] OpenRouter key (user)  
- [ ] Postiz on Railway + OpenRouter for captions  
- [ ] Meta city audience + first boost test  
- [ ] HF token login  
- [ ] One-shot `scripts/bootstrap-stack-m4.sh` (optional next)  
- [ ] Backup vault to external / Drive (folder only, no venvs)  

---

## Commands for Grok later

| Say | Meaning |
|-----|---------|
| build stack | Continue open checklist items |
| stack status | Re-check ports, models, apps |
| transpose to M4 | Walk Migration-New-Machine + this file |
| install harness | Phase 4b CDP harness |
| browse.sh | Search/install site skills via Hermes |
| install openclaw | Phase 6 OpenClaw |
| install qclaw | Phase 6 QClaw option |
| compare local UI | Open WebUI vs Atomic vs Hermes (share) |
| tiktok automation plan | OpenClaw/Postiz/UGC path from share |

---

## Related

- [[SKILL-SET]]  
- [[UNFINISHED-TASKS]]  
- [[MINI-STACK]]  
- [[Migration-New-Machine]]  
- [[Railway-OpenRouter-Postiz]]  
- [[Social-Media-Media-Buying]]  
- [[HuggingFace-Skills-Requirements]]  
- [[Local-AI-Ollama-Gemma]]  
- [[Agent-Setup-Codex-Grok]]  
- [[Video-Editing-Workflow]]  
- browse.sh note: `Desktop/Grok-Agent/notes/BROWSE-SH.md`  
- [[2026-07-18_OpenClaw-TikTok-Automation-Discussion_2d950316]]

---

## DeerFlow + OpenClaw (2026-07-18 update)

| Component | Status |
|-----------|--------|
| OpenClaw CLI | Installed `2026.7.1` — subagent; pause gateway when not needed |
| DeerFlow 2.0 | Cloned + deps installed at `Desktop/Grok-Agent/deer-flow`; OpenRouter models; `make dev` |
| Local Gemma Ollama | **Removed** — cloud OpenRouter only |

Details: [[DeerFlow-Heavy-Lifting]]

