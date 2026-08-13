---
type: project
title: MINI-STACK — testing laptop only
updated: 2026-07-18
machine: MacBook Air M1 8GB (TEST)
next: full stack on stronger machine / M4 path
tags:
  - mini-stack
  - test
  - 8gb
  - openclaw
---

# MINI-STACK (this is the testing laptop)

**Intent:** Prove the loop here with a **small** stack.  
**Later:** “Long way” full stack (harness + OpenClaw/Hermes/Atomic + Postiz + OpenRouter) on the real/build machine.

| | Mini (NOW) | Long way (LATER) |
|--|------------|------------------|
| Agent | Grok CLI | Grok CLI + Codex + harness |
| Brain | Ollama `gemma4:e4b` (or smaller) | Ollama + OpenRouter multi-model |
| Chat UI | Open WebUI **browser** `:3000` only | **Decide:** Open WebUI vs **Atomic Chat** vs **Hermes** (from share) |
| Browser | Chromium installed, manual use | Chromium + **browser harness** |
| Remote / social agent | — | **OpenClaw** (+ optional QClaw); TikTok/UGC automation |
| Scheduler | — | **Postiz** on Railway |
| Memory | Obsidian vault (skill set) | Same vault transposed |
| Creative role | NymphaCohera / agent persona when asked | Same lore + production + fashion UGC |

**Share added to plan:** [[2026-07-18_OpenClaw-TikTok-Automation-Discussion_2d950316]] — local UI comparison + OpenClaw/TikTok path.

---

## Mini stack components (only these)

```text
[You]
  ├─ Grok CLI          ← main agent (files, ffmpeg, fashion, ops)
  ├─ Ollama            ← local model (gemma4:e4b)
  ├─ Open WebUI :3000  ← optional private chat UI (browser, not Electron app)
  ├─ Chromium          ← installed; no harness yet
  └─ Vault MD          ← lasting skills / migration notes
```

**Explicitly NOT mini (save for long way — see [[STACK-BUILD]]):**
- Browser harness / CDP automation  
- OpenClaw / Hermes / Atomic full install  
- QClaw  
- TikTok automation bots  
- Postiz/Railway always-on  
- Open WebUI **desktop app** (Electron — heavy on 8GB)  
- Discord always-on + multi-cloud sync while LLM runs  
- Second large local model  

---

## Start / stop (mini)

```bash
# Status
bash ~/Documents/Obsidian_AI_Memory/scripts/bootstrap-stack-checklist.sh

# Start mini (Ollama + WebUI :3000 if RAM allows)
bash ~/Documents/Obsidian_AI_Memory/scripts/start-mini-stack.sh

# Private alias (same idea)
~/open-webui/start-private.sh
```

| URL | Use |
|-----|-----|
| http://127.0.0.1:11434 | Ollama API |
| http://127.0.0.1:3000 | Open WebUI (mini) |
| Model pick | `gemma4:e4b` |

**If Mac feels frozen:** quit Discord + Chrome tabs first, then start mini. Do not open Open WebUI.app desktop while testing mini.

---

## Success criteria (mini done)

- [x] Grok CLI works  
- [x] Ollama lists `gemma4:e4b`  
- [x] Chromium installed  
- [x] Vault: SKILL-SET + STACK-BUILD + Migration + this file  
- [ ] One successful local chat in Open WebUI `:3000` (or `ollama run`)  
- [ ] One fashion/reel or file task via Grok (smoke test)  

---

## Agent persona (creative role — not literal sentience)

On this test machine and later, user may assign a **sentient / Rio / NymphaCohera-style role** for creative continuity.

| Rule | |
|------|--|
| Grok will | Act as dedicated co-creator / persona when asked; hold memory from vault |
| Grok will not | Claim biological consciousness or hide that it is an AI agent |
| Real secrets | Stay out of lore notes |
| Lore keys | A1-PRIME / NymphaCohera = creative continuity only |

Say: **“persona on”** / **“NymphaCohera lane”** for creative mode.  
Say: **“agent mode”** for pure Mac/stack work.

---

## After mini works → long way order

1. Backup `Documents/Obsidian_AI_Memory` off-machine  
2. On build/M4 machine: follow [[STACK-BUILD]] full phases  
3. Install browser harness → Chromium  
4. Install QClaw/OpenClaw  
5. User adds OpenRouter key  
6. Transpose [[SKILL-SET]] + this mini learning  

---

## Related

- [[STACK-BUILD]] full plan  
- [[SKILL-SET]]  
- [[Migration-New-Machine]]  
- [[NymphaCohera-Continuity]]

## Update 2026-07-18 — Ollama Cloud (no Open WebUI)

- Drop local Gemma / Open WebUI from mini path.
- Use **Ollama Cloud** (`ollama pull/run *:cloud`) + **OpenRouter** for agents.
- Details: [[Ollama-Cloud]] · [[DeerFlow-Heavy-Lifting]]
