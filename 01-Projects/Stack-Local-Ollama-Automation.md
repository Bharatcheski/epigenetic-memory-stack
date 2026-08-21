---
type: project
title: Stack automations — local Ollama Qwen backbone
updated: 2026-07-23
tags: [ollama, qwen, openclaw, hermes, automation]
---

# Full stack — local backup on Ollama (Qwen)

**Local LLM:** `qwen2.5:7b` via Ollama `http://127.0.0.1:11434`  
**Policy:** One local model at a time on 8GB M1. No hermes3 as OpenClaw/Hermes backup.

## Brain map

| Surface | Primary | Local backup (Ollama) | Offline notes |
|---------|---------|----------------------|---------------|
| **Grok CLI** | xAI (this chat) | — (cloud) | Keep for files/ops |
| **OpenClaw** | `ollama/qwen2.5:7b` | same | Channels, post, agent hands |
| **Hermes (Nous)** | `qwen2.5:7b` @ 11434/v1 | same | Desktop off by default; on-demand |
| **Browser Use** | Codex | — | Cookie browser; not Ollama |
| **LiteLLM** | OpenRouter when on | Can point apps → Ollama | Switchable |
| **KiloClaw** | Cloud Kilo | — | Hosted; optional |
| **DeerFlow / Coze Loop** | Parked M4 | — | Not on 8GB |

## Automations inventory → local path

### A. Messaging / post (OpenClaw)
| Automation | How | Local LLM |
|------------|-----|-----------|
| WhatsApp / Telegram / Discord / Slack | `openclaw channels login` + `openclaw message send` | Qwen |
| Dashboard chat | `openclaw dashboard` | Qwen |
| Cron / heartbeats | `openclaw cron` | Qwen |
| Browser plugin (OpenClaw) | plugins.browser | Qwen decides steps |

### B. Desktop / computer use
| Automation | How | Local LLM |
|------------|-----|-----------|
| CuaDriver clicks | Hermes `computer_use` when Hermes open | Qwen |
| Shell / exec | OpenClaw tools.exec + Grok | Qwen / Grok |
| Files / vault | Grok | — |

### C. Browser (cookies)
| Automation | How | Local LLM |
|------------|-----|-----------|
| Meta / Amazon / logged-in sites | Browser Use + Codex | not local |
| OpenClaw headless browser | plugin | Qwen |

### D. Memory / knowledge
| Automation | How | Local LLM |
|------------|-----|-----------|
| Obsidian vault | Grok + Hermes skills | Qwen if Hermes |
| Tolaria MCP | when server up | — |
| LLM wiki | vault `llm-wiki/` | — |

### E. Content / brand
| Automation | How | Local LLM |
|------------|-----|-----------|
| Logo contact sheet / PDFs | Grok scripts | — |
| NymphaCohera books | Grok skill | — |
| Fashion reels | media pipeline | cloud preferred |

### F. Media / infra (later)
| Automation | How | Local |
|------------|-----|-------|
| Postiz | Railway | cloud |
| n8n | install first | can call Ollama |
| ComfyUI / CutClaw | M4 | GPU later |

## Commands

```bash
# Ensure Qwen + wire both
bash ~/Desktop/Grok-Agent/scripts/wire-qwen-nous-claw.sh

# OpenClaw only local Qwen
openclaw models set ollama/qwen2.5:7b
openclaw models fallbacks clear
openclaw gateway restart
openclaw dashboard

# Hermes (Nous) uses same model via config.yaml
# model.default: qwen2.5:7b  base_url: http://127.0.0.1:11434/v1

# Free RAM
ollama stop qwen2.5:7b
bash ~/Desktop/Grok-Agent/scripts/stop-hermes-only.sh
```

## 8GB rules
1. Don’t open Hermes Desktop + heavy Browser Use + OpenClaw agent turn all thrashing.  
2. One Ollama model loaded.  
3. Cloud (OpenRouter/Grok/Codex) for quality spikes; local Qwen for offline agent/chat.
