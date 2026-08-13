---
type: project
title: Browser Use Desktop
updated: 2026-07-18
tags: [browser-use, browser, agents]
status: installed
---

# Browser Use Desktop

**Installed:** `/Applications/Browser Use.app`  
**DMG:** `~/Downloads/Browser-Use-arm64.dmg`  
**Source:** https://github.com/browser-use/desktop (v latest arm64)

## Role in stack

**One browser-agent app** — cookie-synced Chromium agents. Keep Hermes/OpenClaw/DeerFlow **off** when using this for browser tasks.

| Feature | Notes |
|---------|--------|
| Cookie sync | Ports cookies into agent Chromium |
| Global shortcut | Spawn tasks from keyboard |
| WhatsApp | `@BU` trigger (optional channel) |
| Providers | Anthropic (Claude) or Codex (ChatGPT) — **not OpenRouter** |
| **Active provider** | **Codex** (user set 2026-07-18) |
| App status | Running (v0.0.31); hotkey often `Cmd+Shift+Space` |

## Open

```bash
open "/Applications/Browser Use.app"
```

## Policy

- Do **not** open Hermes + Browser Use + OpenClaw + DeerFlow together on 8GB.
- Primary browser agent stack = Browser Use Desktop + **Codex**.
- Hermes browse-sh skills = optional later, not simultaneous.
- Prefer **Default** Chrome profile (preeti.jhawar@gmail.com) for Meta / main Google sessions.
