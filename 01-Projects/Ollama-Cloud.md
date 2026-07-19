---
type: project
title: Ollama Cloud — no local LLM / no Open WebUI
updated: 2026-07-18
tags: [ollama, cloud, openrouter, open-webui]
---

# Ollama Cloud (drop local Ollama models + Open WebUI)

## Why we don’t need local Ollama + Open WebUI anymore

| Old piece | What it did | Why drop it |
|-----------|-------------|-------------|
| **Local Ollama + Gemma** | Ran ~10GB model on M1 8GB | Thrashed RAM; slow; blocked Hermes/DeerFlow |
| **Open WebUI** | Chat UI in front of local Ollama | Extra Electron + Python on ports 8080; only useful for local models |
| **Ollama Cloud** | Same `ollama` CLI/API; models run on ollama.com | Big models without GPU; keeps CLI tools working |
| **OpenRouter** (Hermes/DeerFlow) | Multi-model API (Hy3, Nemotron…) | Agents already use this for heavy work |

**Stack policy:** chat/agents → **OpenRouter** (primary) + **Ollama Cloud** (optional big models). No local LLM weights. No Open WebUI required.

## Account

Already signed in: `ollama signin` → user on this Mac  
API key (direct `https://ollama.com` without local daemon): [ollama.com/settings/keys](https://ollama.com/settings/keys) → set `OLLAMA_API_KEY` in `~/.hermes/.env` if needed.

## Use cloud models

```bash
# list / pull cloud (pulls a tiny stub; inference is remote)
ollama pull gemma4:31b-cloud   # or other *:cloud from library
ollama run gemma4:31b-cloud

# via local daemon still (forwards to cloud after signin)
curl http://localhost:11434/api/chat -d '{
  "model": "gemma4:31b-cloud",
  "messages": [{"role":"user","content":"hi"}],
  "stream": false
}'
```

Direct API (no local ollama process):

```bash
export OLLAMA_API_KEY=...   # from ollama.com/settings/keys
curl https://ollama.com/api/chat \
  -H "Authorization: Bearer $OLLAMA_API_KEY" \
  -d '{"model":"gpt-oss:120b","messages":[{"role":"user","content":"hi"}],"stream":false}'
```

## Open WebUI

- Quit when not needed: close **Open WebUI.app**
- Prefer **DeerFlow** (`http://localhost:2026`) or Hermes CLI for agent UI
- Do not set Open WebUI as login item on 8GB Mac

## Removed

- Local `gemma4:e4b` (~9.6 GB)
- Local `all-minilm` (optional embeddings; re-pull only if a tool needs it)
