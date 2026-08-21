---
type: project
title: OpenClaw full install
updated: 2026-07-18
tags: [openclaw, hermes, openrouter]
status: full-installed
---

# OpenClaw — full install (2026-07-18)

| Item | Value |
|------|--------|
| Version | `2026.7.1-2` |
| Binary | `~/.local/bin/openclaw` |
| Config | `~/.openclaw/openclaw.json` |
| Workspace | `~/.openclaw/workspace` |
| Gateway | LaunchAgent **running** · `http://127.0.0.1:18789/` |
| Auth | OpenRouter (from Hermes key) |
| Channels | None yet (skipped; add later) |
| Skills eligible | 23 |
| Plugins loaded | 50 |

## Pause / resume (8GB)

```bash
export PATH="$HOME/.local/bin:$PATH"
openclaw gateway stop     # pause
openclaw gateway start    # resume
openclaw gateway status
openclaw doctor
openclaw status
```

## Dashboard

http://127.0.0.1/18789/ → actually **http://127.0.0.1:18789/**

## Notes

- Uses Hermes Node for daemon if Homebrew Node is too new (25.x unsupported range).
- Role: subagent / channels / personal agent — Hermes remains coding/skills primary; DeerFlow heavy lift.
