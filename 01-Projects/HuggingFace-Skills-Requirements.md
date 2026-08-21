---
type: project
title: HuggingFace requirements for skills / local AI
updated: 2026-07-17
tags: [huggingface, skills, open-webui, embeddings]
---

# HuggingFace — what this Mac needs for skills

## Already on disk

| Item | Path / value | Size | Used by |
|------|----------------|------|---------|
| Embedding model | `~/.cache/huggingface/hub/models--sentence-transformers--all-MiniLM-L6-v2` | ~956 MB | Open WebUI RAG / search (also mirrored as Ollama `all-minilm`) |
| HF agent harness registry | `~/.cache/huggingface/.agent_harnesses.json` | small | Detects coding agents (Grok, Codex, Cursor, OpenClaw, etc.) — **not** a model download |

## What you need for skills (checklist)

### 1. Optional but recommended: Hugging Face token
- Create at: https://huggingface.co/settings/tokens  
- Save as: `~/.cache/huggingface/token` **or** env `HF_TOKEN` / `HUGGING_FACE_HUB_TOKEN`  
- Needed when a skill pulls **gated** models (many Llama / Mistral weights) or rate-limited downloads  
- **Not required** for public `all-MiniLM-L6-v2` once cached  

### 2. Disk budget (8 GB RAM Mac — keep light)
| Skill type | Typical HF need | Avoid on 8 GB |
|------------|-----------------|---------------|
| RAG / chat search | MiniLM (~1 GB) — **done** | Large embedding models |
| Image gen local | SD/Flux weights multi-GB | Full Flux / SDXL on this Air |
| Browser / agent harness | Usually **no** HF model (uses Chromium + LLM API) | Loading local 7B+ while Chrome open |
| “Skills” packages that call HF Inference API | Token + internet only | Offline full weights |

### 3. What Grok CLI skills need from HF
- **Most Grok built-in skills** (design, review, game assets, resume-*) do **not** need HuggingFace.  
- **Open WebUI knowledge/RAG** used MiniLM → already downloaded (that’s why the app hung on “waiting for connection”).  
- **Future QClaw / OpenClaw / browser-harness** → prefer **API models** (Ollama `gemma4:e4b` or OpenRouter), not more HF giant weights on this 8 GB machine.

### 4. Safe defaults for this laptop
1. Keep **one** embedding model (MiniLM) — do not install a second.  
2. Use **Ollama** for chat models, not duplicate HF Transformers copies.  
3. Add `HF_TOKEN` only when a install fails with “gated repo” / 401.  
4. Never run HF download + Ollama chat + Open WebUI + 4 cloud sync apps at once.

## Commands (when needed)

```bash
# Login (stores token)
huggingface-cli login
# or: echo "hf_..." > ~/.cache/huggingface/token && chmod 600 ~/.cache/huggingface/token

# See cache size
du -sh ~/.cache/huggingface

# Clear unused HF cache if disk tight (careful)
# huggingface-cli delete-cache
```


## Takeover (2026-07-17)

See [[HuggingFace-Takeover]] — CLI installed; token via `scripts/hf-login-from-file.sh`.
