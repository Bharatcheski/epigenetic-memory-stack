---
type: project
title: OpenClaw computer control — light vs medium
updated: 2026-07-18
tags: [openclaw, security, exec, browser]
---

# How OpenClaw controls this Mac

OpenClaw does **not** need full screen takeover for light/medium work. Control is layered:

| Layer | What it does | Light | Medium |
|-------|----------------|-------|--------|
| **Chat / Control UI** | You talk; agent plans | ✓ | ✓ |
| **Workspace files** | Read/write `~/.openclaw/workspace` | ✓ | ✓ |
| **Browser plugin** | Drive a browser (sites, forms) | ✓ | ✓ |
| **Host exec** | Run terminal commands on the Mac | allowlist + auto | ask or wider allowlist |
| **Full GUI / click desktop** | Accessibility + screen (Hermes CUA or Mac companion) | ✗ | optional |

**Already set for light duty:** `tools.exec.mode = auto`, `tools.profile = coding`.

## Light duty (daily — default now)

Use for: files in workspace, web research, small shell (ls, git status, open apps carefully), chat automation prep.

```bash
export PATH="$HOME/.local/bin:$PATH"
openclaw config set tools.exec.mode auto
openclaw gateway restart
openclaw dashboard   # always with token
```

In Control UI when a command needs OK:

- **Allow once** — one-off  
- **Always allow** — adds to allowlist (keep list small)

macOS: you usually **do not** need Accessibility for light.

## Medium duty (when you ask)

Use for: multi-step scripts, broader shell, more browser automation, install tools.

```bash
# Option A — review every new command shape
openclaw config set tools.exec.mode ask
openclaw gateway restart

# Option B — still allowlist but you widen patterns in UI
# Control UI → Nodes → Exec approvals → edit allowlist → Save
```

macOS if agent needs clicks on other apps:

- System Settings → Privacy & Security → **Accessibility** (OpenClaw / helper)  
- **Screen Recording** if capturing UI  
Docs: https://docs.openclaw.ai/platforms/mac/permissions  

## Heavy / full (avoid on 8GB)

```bash
# only if you fully trust the host for a session
openclaw config set tools.exec.mode full   # no prompts — careful
```

Prefer **Hermes computer_use** or **DeerFlow** for heavy multi-step work, not full OpenClaw always-on.

## Hermes vs OpenClaw control

| | OpenClaw | Hermes |
|--|----------|--------|
| Best for | Chat agent + exec + browser + later channels | Coding + skills + Tolaria + computer_use |
| Desktop clicks | Limited unless Mac companion + TCC | **computer_use** (CuaDriver) when enabled |
| Pause | `openclaw gateway stop` | just leave session |

## Check status

```bash
openclaw status
openclaw exec-policy show
openclaw approvals get
openclaw gateway status
```

## Pause all computer control

```bash
openclaw gateway stop
```
