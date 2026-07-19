---
type: chat
source: grok-cli
platform: xAI Grok CLI
session_id: 019f328b-9f9f-7572-9dcb-28c3d4a986e2
title: "Open WebUI Self-Hosted AI Platform Installation"
created: 2026-07-05
updated: 2026-07-05
model: grok-composer-2.5-fast
messages: 155
project: Fashion-Catalogue-Global-Indian
tags:
  - chat
  - grok
  - xai
  - grok-cli
---

# Open WebUI Self-Hosted AI Platform Installation

> Source: **Grok CLI (xAI)** · Session `019f328b-9f9f…` · 2026-07-05 → 2026-07-05 · model `grok-composer-2.5-fast`

**Project:** [[Fashion-Catalogue-Global-Indian]]

---

### **You**

Open WebUI: Self-Hosted AI Platform install

### **Grok**

I'll help you install Open WebUI. Checking your environment and the current installation steps.

### **Grok**

Ollama is already on the system; Docker isn't. I'll check what's running and pull the official install options.

### **Grok**

Ollama is running locally. Docker isn't installed, so I'll use the Python install path and check for Homebrew.

### **Grok**

Installing Open WebUI with Python in a virtual environment, since Docker isn't available and Ollama is already running.

### **Grok**

Open WebUI needs Python 3.11 or 3.12 — installing a compatible version.

### **Grok**

The install finished — I'll verify it and start Open WebUI.

### **Grok**

Starting Open WebUI and creating a startup script.

### **Grok**

First startup is downloading embedding models — waiting for it to finish.

### **You**

run python if docker is not availabel

### **Grok**

Checking whether the Python install is running and bringing it up if needed.

### **Grok**

Open WebUI is already running via Python (no Docker). Here's the setup:

## Status

| Item | Details |
|------|---------|
| **URL** | [http://localhost:3000](http://localhost:3000) |
| **Install path** | `/Users/preetijhawar/open-webui` |
| **Version** | v0.10.2 |
| **Ollama** | Connected at `http://127.0.0.1:11434` |

## First-time setup

1. Open [http://localhost:3000](http://localhost:3000) in your browser.
2. Create an admin account (first user becomes admin).
3. Pull a model in Ollama if you don't have one yet:

```bash
ollama pull llama3.2
```

## Start / stop

**Start:**
```bash
/Users/preetijhawar/open-webui/start.sh
```

**Stop:**
```bash
pkill -f "open-webui serve"
```

The server is running in the background now. First startup downloaded embedding models (~3 minutes); it should be faster on future restarts.

Want me to pull a default Ollama model or set it to start automatically on login?

### **You**

its logged in

### **Grok**

Good — you're in. I'll quickly verify Ollama is connected and whether any models are available.

### **Grok**

You're logged in and Open WebUI is ready.

One thing to do next: **Ollama has no models yet**, so chat won't work until you pull one. In Terminal:

```bash
ollama pull llama3.2
```

Smaller/faster option:

```bash
ollama pull phi3:mini
```

After it finishes, refresh Open WebUI — the model should show up in the model picker at the top.

**Quick tips in the UI:**
- **New chat** — start from the sidebar
- **Model selector** — top of the chat window
- **Admin settings** — gear icon → Connections (Ollama should already be at `http://127.0.0.1:11434`)

Want me to pull a model for you now?

### **You**

qwen and gemma

### **Grok**

Pulling Qwen and Gemma models into Ollama now.

### **You**

qwen 3.7

### **Grok**

Checking available Qwen models and pulling the right one.

### **Grok**

No exact `qwen3.7` on Ollama — pulling `qwen3:8b` (closest Qwen 3 ~7B) and stopping the older `qwen2.5:7b` download.

### **Grok**

There isn't an official **`qwen3.7`** model on Ollama yet. I started the closest match:

| Model | Ollama tag | Size | Status |
|-------|-----------|------|--------|
| **Qwen 3 (~7B)** | `qwen3:8b` | 5.2 GB | Downloading now |
| **Gemma 3** | `gemma3:4b` | 3.3 GB | ~16% done |

I stopped the older `qwen2.5:7b` download since you asked for Qwen 3.

When both finish, refresh Open WebUI and pick **qwen3:8b** or **gemma3:4b** from the model dropdown.

If you meant a different model (e.g. `qwen3.6:27b` or `qwen3.5:9b`), say which one and I'll pull it.

### **Grok**

Downloads are still running:

| Model | Progress | ETA |
|-------|----------|-----|
| **gemma3:4b** | ~17% (584 MB / 3.3 GB) | ~6 min |
| **qwen3:8b** | ~1% (31 MB / 5.2 GB) | ~11 min |

`qwen2.5:7b` was stopped as planned. Once both finish, refresh Open WebUI at [http://localhost:3000](http://localhost:3000) and the models will appear in the dropdown.

### **You**

3.6 qwen

### **Grok**

**Qwen 3.6 won't run on this Mac** — you have **8 GB RAM**, and the smallest Qwen 3.6 variant is **`qwen3.6:27b` at 17 GB**. Ollama needs more RAM than the model file size, so it would fail to load even after a long download.

Qwen 3.6 only comes in large sizes:

| Model | Size | Fits 8 GB? |
|-------|------|------------|
| `qwen3.6:27b` | 17 GB | No |
| `qwen3.6:35b` | 24 GB | No |

**What's downloading now** (these will work on your machine):

| Model | Size | Status |
|-------|------|--------|
| `qwen3:8b` | 5.2 GB | In progress |
| `gemma3:4b` | 3.3 GB | In progress |

**Closest Qwen options that fit 8 GB:**
- `qwen3:8b` — Qwen 3, strong general chat
- `qwen3.5:4b` — newer Qwen 3.5, multimodal (vision + text)

I didn't start the Qwen 3.6 download to avoid wasting ~17 GB. If you have a machine with **16 GB+ RAM**, say the word and I'll pull `qwen3.6:27b` there.

For now, let `qwen3:8b` and `gemma3:4b` finish, then refresh Open WebUI and pick one from the model dropdown.

### **You**

Stop ,odel pull have no space
