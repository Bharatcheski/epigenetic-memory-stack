---
type: project
title: LiteLLM local router
updated: 2026-07-18
tags: [litellm, openrouter, router]
status: installed-switchable
---

# LiteLLM (decision 2026-07-18)

**Installed and verified.** Default **OFF** on M1 8GB (saves ~250–300 MB). Switch on when multiple apps need one OpenAI base URL.

| Item | Path / value |
|------|----------------|
| Binary | `~/.local/bin/litellm` → venv in `~/Library/Caches/litellm-proxy` |
| Version | 1.92.0 |
| Config | `~/.litellm/config.yaml` |
| Auth key | `~/.litellm/master.key` (local only) |
| OpenRouter | from `~/.hermes/.env` |
| Endpoint | `http://127.0.0.1:4000` |

## Commands
```bash
~/.litellm/start.sh
~/.litellm/stop.sh
```

## Aliases
`hy3` · `free` · `auto` · `gpt-4o-mini` · `claude-haiku` · `openrouter/*`

## Stack
- Hermes / Grok can keep using OpenRouter **directly**.
- Point apps at LiteLLM only when you want a shared gateway.
- OpenClaw channels later can use this base URL on M4.

Smoke test (2026-07-18): `/v1/chat/completions` model `hy3` → `OK`.
