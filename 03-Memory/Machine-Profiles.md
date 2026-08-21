---
type: memory
title: Machine Profiles — M1, M4, M5 full stack
tags: [memory, multi-machine, m1, m4, m5, stack]
updated: 2026-08-12
---

# Machine profiles

Three-Mac layout. **GitHub + GitLab** both mirror `tolaria-vault`. Pull before work, push to **both** when done.

## Overview

| ID | Machine | User | Chip | RAM | Role |
|----|---------|------|------|-----|------|
| **1** | Bharat Preeti Mac M1 | `preetijhawar` | M1 | 8 GB | Test laptop — [[MINI-STACK]] |
| **2** | This Mac (primary) | `bharatpreeti` | M4 | — | Primary build — [[STACK-BUILD]] |
| **3** | Upcoming M5 | `bharatpreeti` | M5 | 16 GB (target) | Production — full stack + Metal |

## Paths (every machine)

```bash
VAULT="$HOME/Documents/Obsidian_AI_Memory"
ln -sf "$VAULT" "$HOME/Desktop/tolaria-vault"   # optional shortcut
```

| App | Path on this machine |
|-----|----------------------|
| Vault root | `$HOME/Documents/Obsidian_AI_Memory` |
| Tolaria MCP | `$HOME/Desktop/Grok-Agent/tolaria-mcp` |
| Grok-Agent | `$HOME/Desktop/Grok-Agent` |
| Cursor MCP | `$HOME/.cursor/mcp.json` |
| cua-driver | `$HOME/.local/bin/cua-driver` |

## Per-machine env (`~/.zshrc` or `scripts/machine-env.sh`)

```bash
export OBSIDIAN_VAULT_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_WORK_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_PERSONAL_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_GIT_REMOTE=origin
export TOLARIA_GIT_BRANCH=main
export MACHINE_ID=m4-bharatpreeti   # change: m1-bharat-preeti | m4-bharatpreeti | m5-machine-3
```

## Full stack checklist

### Machine 1 — M1 8GB (`preetijhawar`) — **verified 2026-08-17**

- [x] Vault on GitHub `Bharatcheski/tolaria-vault` + git sync enabled
- [x] Obsidian + Tolaria + Antigravity IDE + Browser Use + OpenClaw
- [x] **Local Model Policy**: Heavy 9B models (Qwen 9B) **disabled** to eliminate swap thrashing.
- [x] **Primary Reasoning**: Cloud APIs (Gemini Pro, OpenRouter, Grok 4.5).
- [x] **PydanticAI / Local Extraction**: Light tier only (`ibm/granite-4-h-tiny` ~1.2GB or `qwen2.5:1.5b` ~1.1GB).
- [x] OpenClaw default routed to `openrouter/auto`.
- [x] `Desktop/tolaria-vault` symlink + `scripts/machine-env.sh`

Snapshot: `03-Memory/Machine-Snapshots/2026-08-13-preetijhawar-preetis-macbook-air.md`

Bootstrap: `scripts/bootstrap-machine.sh m1-bharat-preeti`

### Machine 2 — M4 (`bharatpreeti`) — **current**

- [x] Vault synced via GitHub
- [x] Obsidian + Tolaria installed
- [x] Ollama removed → MLX + llama.cpp (Metal)
- [x] cua-driver 0.19.3
- [x] Common endpoints + machine profiles in vault
- [x] GitLab mirror remote `gitlab`

Bootstrap: `scripts/bootstrap-machine.sh m4-bharatpreeti`

### Machine 3 — M5 (upcoming)

- [ ] Clone vault from GitHub or GitLab
- [ ] `brew install --cask obsidian tolaria`
- [ ] `brew install mlx mlx-lm llama.cpp`
- [ ] Copy `~/.cursor/mcp.json` from M4 (adjust paths)
- [ ] Install cua-driver per [[Computer-Use-Setup]]
- [ ] Cursor Cloud Agent for CUDA workloads (not local)
- [ ] 16 GB RAM — can run Hermes + Browser Use + MLX sequentially

Bootstrap: `scripts/bootstrap-machine.sh m5-machine-3`

## Git sync (all machines)

```bash
cd "$HOME/Documents/Obsidian_AI_Memory"
git pull --rebase origin main
# … work …
git push origin main
git push gitlab main
```

## CUDA policy

| Machine | Local CUDA | Alternative |
|---------|------------|-------------|
| M1, M4, M5 Mac | **No** | MLX / Metal / llama.cpp |
| Cursor Cloud VM | **Yes** | `~/setup-cuda-cloud-vm.sh` |

## Related

- [[Common-Endpoints]]
- [[Multi-Machine-Sync]]
- [[STACK-BUILD]]
- [[Migration-New-Machine]]
