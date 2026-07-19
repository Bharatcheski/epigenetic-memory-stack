---
type: project
title: OpenRouter for Grok + Hermes
updated: 2026-07-18
tags: [openrouter, hermes, grok]
---

# OpenRouter — linked

| Who | How |
|-----|-----|
| **Hermes** | `~/.hermes/.env` → OPENROUTER_API_KEY |
| **Grok CLI tools** | `~/.config/openrouter/api_key` + scripts below |
| **Postiz later** | Railway env |

## Helpers
```bash
~/Desktop/Grok-Agent/scripts/openrouter-chat.sh "prompt"
python3 ~/Desktop/Grok-Agent/scripts/openrouter_client.py "prompt"
```

## Models
- Working free default: `tencent/hy3:free` (see `~/.config/openrouter/default_model`)
- Paid models (Claude Sonnet etc.) need **OpenRouter credits** — 402 Payment Required without balance

## Important
Grok Build CLI is still powered by **xAI**. OpenRouter is an **extra** API Grok can call for other models / Hermes alignment.
