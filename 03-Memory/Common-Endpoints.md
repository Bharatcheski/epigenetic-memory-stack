---
type: memory
title: Common Endpoints — MCP, services, remotes
tags: [memory, endpoints, mcp, stack, multi-machine]
updated: 2026-08-12
---

# Common endpoints

Machine-agnostic ports and URLs. Paths use `$HOME` — see [[Machine-Profiles]] per Mac.

**Source file:** `scripts/common-endpoints.json` (agents can parse JSON).

## Git remotes

| Remote | URL | Role |
|--------|-----|------|
| `origin` | `https://github.com/Bharatcheski/tolaria-vault` | Primary (GitHub) |
| `gitlab` | `https://gitlab.com/Bharatcheski/tolaria-vault` | Mirror |

## Local services (127.0.0.1)

| Service | URL | Notes |
|---------|-----|-------|
| MLX LM server | `http://127.0.0.1:8080` | Metal LLM (replaces Ollama on M4+) |
| OpenClaw gateway | `ws://127.0.0.1:18789` | MCP via `openclaw mcp serve` |
| Open WebUI (app) | `http://127.0.0.1:8080` | Conflict with MLX — run one |
| Open WebUI (scripts) | `http://127.0.0.1:3000` | `~/open-webui/` |
| LiteLLM router | `http://127.0.0.1:4000` | Default OFF on 8GB |
| DeerFlow dev | `http://127.0.0.1:5173` | `~/Desktop/Grok-Agent/deer-flow` |
| Chrome CDP | `http://127.0.0.1:9222` | Playwright / harness |
| Tolaria WebKit | `http://127.0.0.1:9223` | cua-driver `webkit_inspector_port` |

## Cloud

| Service | URL |
|---------|-----|
| OpenRouter API | `https://openrouter.ai/api/v1` |
| Cursor Cloud Agents | `https://cursor.com/agents` |
| CUDA (not on Mac) | Cloud Agent Linux GPU VM — see `~/setup-cuda-cloud-vm.sh` |

## Tolaria MCP tools (common API surface)

All vault operations go through these seven tools (configured in `~/.cursor/mcp.json`):

- `tolaria_get_taxonomy`
- `tolaria_list_notes`
- `tolaria_read_note`
- `tolaria_create_note`
- `tolaria_update_note`
- `tolaria_capture`
- `tolaria_delete_note`

Vault env: `TOLARIA_WORK_PATH` + `TOLARIA_PERSONAL_PATH` → vault root on **this** machine.

## Desktop control (cua-driver)

| App | Bundle ID | Inspector |
|-----|-----------|-----------|
| Tolaria | `club.refactoring.tolaria` | port `9223` |
| Obsidian | `md.obsidian` | — |

Session workflow: `start_session` → `launch_app` → `get_window_state` → act → `end_session`.

## Related

- [[Machine-Profiles]]
- [[Multi-Machine-Sync]]
- [[CURSOR-MCP]] (in `00-Agent/Master-Tool-Skill-Lists/`)
