---
title: "Harness + Screen Control (Cursor, Codex, Nous, Grok)"
tags: [cua-driver, harness, screen-control, cursor, codex, hermes]
status: active
created: 2026-08-07
---

# Screen control harness (CuaDriver)

## What is the harness
**CuaDriver** (`cua-driver`) = computer-use driver: screenshot, click, type, windows, browser control.

## Always-allow (Cursor)
- `~/.cursor/permissions.json` → `approvalMode: unrestricted`
- MCP allow: `cua-driver:*` (and openclaw/tolaria)
- Cursor MCP server: `cua-driver` via `cua-driver mcp`

## Who uses it
| Agent | How |
|-------|-----|
| **Cursor** | MCP `cua-driver` tools auto-approved |
| **Codex** | plugin `computer-use@openai-bundled` + MCP computer-use |
| **Nous / Hermes** | toolset `computer_use` enabled + cua-driver skills |
| **Grok** | terminal can call `cua-driver` / Hermes CU; Cursor MCP when in Cursor |

## macOS permissions (required once)
System Settings → Privacy & Security:
- **Screen Recording** → CuaDriver ✅
- **Accessibility** → CuaDriver ✅

```bash
cua-driver permissions grant
cua-driver permissions status
hermes computer-use doctor
```

## Verify
```bash
cua-driver status
cua-driver list-tools | head
cua-driver skills status
```

## Safety
Screen control can click anything on the Mac. Prefer narrow tasks. M1 8GB: don't stack heavy local models + CU vision.
