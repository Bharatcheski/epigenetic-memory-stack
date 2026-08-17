---
type: setup
title: Bionic + Granite 4 H-Tiny
tags: [bionic, granite, lm-studio, local]
updated: 2026-08-16
machine: preetijhawar
status: verified
---

# Bionic + IBM Granite (local)

**Bionic** (Element Labs desktop agent, v1.0.7+2) embeds the **LM Studio** local runtime. Granite is downloaded, loadable, and inference-verified on this Mac.

## What's installed

| Component | Location / version |
|-----------|-------------------|
| Bionic | `/Applications/Bionic.app` (v1.0.7+2) |
| LM Studio (optional GUI) | `/Applications/LM Studio.app` — **not required** for Bionic chat |
| `lms` CLI | `/Users/preetijhawar/.lmstudio/bin/lms` |
| Granite model | `ibm/granite-4-h-tiny` — Q4_K_M, 4.23 GB on disk |
| Models folder | `/Users/preetijhawar/.lmstudio/models/` |
| Vault project folder | `01-Projects/Bionic-Local-Memory/` |
| Local API | `http://127.0.0.1:1234/v1` (served by Bionic when running) |

### Models on disk (`lms ls`)

| Model | Size | Notes |
|-------|------|-------|
| `ibm/granite-4-h-tiny` | 4.23 GB | **PRIMARY** — MoE 7B total / ~1B active, tool-calling |
| `qwen/qwen3.5-9b` | 5.98 GB | Secondary — unload before loading Granite |
| `text-embedding-nomic-embed-text-v1.5` | 84 MB | Embeddings only |

## Architecture (how it actually works)

```
Bionic.app
  ├── Embedded LM Studio runtime (llama-server on Metal)
  ├── LM Link connector (lmlink-connector)
  └── OpenAI-compatible API on 127.0.0.1:1234
```

- **You do not need LM Studio.app open.** Bionic runs its own embedded runtime.
- `lms` CLI talks to the same Bionic/LM Studio backend.
- Opening LM Studio.app separately can create a **stale LM Link peer** and error spam in logs — harmless for local inference but confusing in Settings UI.

## Use Granite in Bionic (daily workflow)

1. **Close memory hogs** — on M1 8GB, quit browsers with many tabs, other LLM apps, etc.
2. **Open Bionic** (wait ~15 s for runtime to initialize on cold start).
3. **Settings → Local Models → Library** — confirm `ibm/granite-4-h-tiny` is listed (pinned).
4. If Granite is not loaded: click it → **Load**. Wait for "loaded successfully".
5. **New session** → model picker → **Local** → `ibm/granite-4-h-tiny`.
   - Do **not** pick a cloud model (e.g. Grok, Claude) if you want local Granite.
6. Send a short test message. **First reply may take 5–15 s** under memory pressure — this is normal on 8 GB.
7. For vault-linked work, open project folder:
   `/Users/preetijhawar/Documents/Obsidian_AI_Memory/01-Projects/Bionic-Local-Memory/`

## CLI verification (copy-paste)

```bash
# What's loaded?
lms ps

# List models on disk
lms ls

# Load Granite (if not already in memory)
lms load ibm/granite-4-h-tiny -y

# Unload Qwen first if switching models (M1 8GB — one heavy model at a time)
lms unload qwen/qwen3.5-9b -y

# Non-interactive chat test
lms chat ibm/granite-4-h-tiny -p "Reply with only: OK" -y

# API test (Bionic must be running)
curl -s http://127.0.0.1:1234/v1/models | python3 -m json.tool

curl -s http://127.0.0.1:1234/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"ibm/granite-4-h-tiny","messages":[{"role":"user","content":"Say hello in 3 words."}],"max_tokens":20}'
```

### Verified results (2026-08-16)

| Check | Result |
|-------|--------|
| `lms ps` | `ibm/granite-4-h-tiny` IDLE, 4.23 GB, ctx 16384 |
| `lms server status` | Running on port 1234 |
| `lms chat -p "OK"` | Returned `OK` (~8 s) |
| API chat completion | Returned `Greetings, Earthling!` (~10 s) |
| `lms ls` | Granite shows ✓ LOADED |

## M1 8GB notes

- **Granite 4 H-Tiny** is the right pick: 7B total / ~1B active (MoE), tool-calling capable.
- **Never load Granite + Qwen3.5-9b together** — unload one before loading the other.
- System was at **~10% memory free** with heavy swap during verification — inference still worked but was slow.
- If memory is tight, use **Granite 4 H-Micro** (3B) — search `granite-4-h-micro` in Settings → Local Models → Explore.
- `modelLoadingGuardrails` is set to **high** in Bionic settings — large models may prompt before load.

## Troubleshooting

### "Granite loaded successfully" but chat doesn't respond

| Cause | Fix |
|-------|-----|
| Cloud model selected in chat | Model picker → **Local** → `ibm/granite-4-h-tiny` |
| Model loaded but first token slow | Wait 10–15 s; memory pressure on 8 GB is normal |
| Prior session interrupted test | Re-run CLI verification above — load ≠ chat working until you send a message |
| Qwen also loaded | `lms unload qwen/qwen3.5-9b -y` then reload Granite |

### LM Link errors in `~/Library/Logs/Bionic/main.log`

Log pattern: `peer_keepalive_timeout` or `Cannot keepalive because device was offline`.

- **Cause:** Stale LM Link peer (often from LM Studio.app opened previously or another device on the network).
- **Impact:** Log noise and possible Settings UI flicker — **does not block local Granite inference**.
- **Fix:** Quit LM Studio.app if open. In Bionic Settings → Local Models, ignore disconnected remote devices. Restart Bionic if Settings looks stuck.

### API returns connection refused

```bash
# Start server (Bionic usually does this automatically)
lms server start

# Confirm port
lms server status
lsof -i :1234
```

Port 1234 should show **Bionic** listening when Bionic is the active runtime.

### `lms load` fails or hangs

1. Quit other heavy apps.
2. `lms unload --all -y`
3. `lms load ibm/granite-4-h-tiny -y`
4. If still failing: restart Bionic, wait 15 s, retry.

### Bionic can't see the model

- Settings → Local Models → Library should list downloaded models.
- If empty: confirm files exist under `~/.lmstudio/models/lmstudio-community/granite-4.0-h-tiny-GGUF/`.
- Re-download from Settings → Local Models → Explore → search `granite-4-h-tiny`.

## Ollama path (alternate — not for Bionic)

Ollama is installed but has no models pulled. Stack tools that expect Ollama (not Bionic):

```bash
ollama pull granite4:tiny-h
```

Bionic does **not** use Ollama — it uses the embedded LM Studio runtime.

## Log locations

| Log | Path |
|-----|------|
| Bionic main | `~/Library/Logs/Bionic/main.log` |
| Bionic server | `~/.lmstudio/apps/bionic/server-logs/` |
| LM Studio server | `~/.lmstudio/server-logs/` |

## Quick health check (one-liner)

```bash
lms ps && curl -sf http://127.0.0.1:1234/v1/models | python3 -c "import sys,json; print('API OK:', [m['id'] for m in json.load(sys.stdin)['data']])"
```

Expected: Granite in `lms ps`, API lists `ibm/granite-4-h-tiny`.
