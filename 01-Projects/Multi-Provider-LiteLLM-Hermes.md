---
type: project
title: Multi-provider — Hermes + LiteLLM + Coze Loop
updated: 2026-07-18
tags: [hermes, litellm, fireworks, novita, coze, openrouter]
---

# Multi-provider stack (decision)

## Opened / running
| Thing | Status |
|-------|--------|
| **Hermes.app** | Open (desktop chat + CuaDriver) |
| **Browser Use** | Open (cookie browser + Codex) |
| **LiteLLM** | `http://127.0.0.1:4000` switchable |
| **Coze** web | Browser tab (no local Docker on M1) |
| **Fireworks / Novita** key pages | Browser tabs for signup |

## Hermes “atomic” surfaces
| Surface | How |
|---------|-----|
| **Hermes Desktop** | `/Applications/Hermes.app` — GUI chat |
| **Hermes CLI chat** | `hermes chat` |
| Primary model now | OpenRouter `tencent/hy3:free` |

## Providers

| Provider | Hermes env | LiteLLM alias | Status |
|----------|------------|---------------|--------|
| **OpenRouter** | `OPENROUTER_API_KEY` | `hy3` `free` `auto` | ✅ live |
| **Fireworks** | `FIREWORKS_API_KEY` | `fireworks-kimi` `fireworks/*` | ⬜ need key |
| **Novita** | `NOVITA_API_KEY` | `novita-deepseek` `novita/*` | ⬜ need key |
| **Coze / Coze Loop** | `COZE_API_KEY` + web | N/A local | ⬜ web now; **Loop self-host = Docker → M4** |

### Add keys (you paste once; never into chat)
```bash
~/.litellm/add-provider-key.sh fireworks
~/.litellm/add-provider-key.sh novita
~/.litellm/add-provider-key.sh coze
~/.litellm/stop.sh && ~/.litellm/start.sh
```

### Hermes direct use after keys
```bash
hermes chat --provider fireworks --model accounts/fireworks/models/llama-v3p1-8b-instruct
hermes chat --provider novita --model deepseek/deepseek-v3.1
# fallback chain (interactive):
hermes fallback add
```

### LiteLLM for any OpenAI-compatible app
```bash
~/.litellm/start.sh
export OPENAI_API_BASE=http://127.0.0.1:4000/v1
export OPENAI_API_KEY=$(cat ~/.litellm/master.key)
```

## Coze Loop
- Product: agent ops (prompt eval, monitoring) — https://github.com/coze-dev/coze-loop  
- **Needs Docker** — not on this M1. Use **coze.com** cloud for now; full Loop on **M4**.

## Policy
- Day: Grok + Hermes Desktop/Chat + Browser Use  
- Router: LiteLLM when multi-app  
- OpenClaw: switchable  
- Heavy: Coze Loop + DeerFlow on M4  
