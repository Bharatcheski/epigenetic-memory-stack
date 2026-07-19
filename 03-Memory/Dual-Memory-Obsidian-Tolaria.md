---
type: memory
title: Dual Memory — Obsidian + Tolaria
tags: [memory, obsidian, tolaria, hermes, grok]
updated: 2026-07-18
---

# Dual Memory — Obsidian + Tolaria

One vault, two front-ends, Hermes owns Tolaria wiring for agents.

## Shared vault (source of truth)

`/Users/preetijhawar/Documents/Obsidian_AI_Memory`

| Layer | Who | How |
|-------|-----|-----|
| **Obsidian** | You + agents (file tools / obsidian skill) | Open folder as vault; `OBSIDIAN_VAULT_PATH` |
| **Tolaria.app** | You (desktop KB) | Open same folder in Tolaria |
| **Tolaria MCP** | **Hermes** + Grok CLI | `tolaria_*` tools → `TOLARIA_WORK_PATH` |
| **Hermes built-in** | Hermes sessions | `~/.hermes/memories/MEMORY.md` + `USER.md` |

## Hermes config (done)

- Model: `tencent/hy3:free` via OpenRouter
- `mcp_servers.tolaria` → node `~/Desktop/Grok-Agent/tolaria-mcp/dist/index.js`
- Env: `TOLARIA_DISABLE_GIT_SYNC=true` (vault is not a git repo)
- Skills: `obsidian`, `second-brain-stack`

## Write policy

| Content | Where |
|---------|--------|
| Stable project facts, SOPs, preferences | `03-Memory/` |
| Agent profiles / skill set | `00-Agent/` |
| Project hubs | `01-Projects/` |
| Chat exports | `02-Chats/` |
| Ephemeral session facts | Hermes `MEMORY.md` |
| **Never** | API keys / passwords in markdown |

## Verify

```bash
hermes mcp test tolaria   # 7 tools
hermes config get model   # tencent/hy3:free
ls "$OBSIDIAN_VAULT_PATH/HOME.md"
```
