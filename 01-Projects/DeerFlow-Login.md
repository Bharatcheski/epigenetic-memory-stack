---
type: project
title: DeerFlow local login
updated: 2026-07-18
tags: [deerflow, local]
---

# DeerFlow chat access (this Mac)

## Open

1. http://127.0.0.1:2026/login  
2. Or http://127.0.0.1:2026/workspace (redirects to login if needed)

## Account (created on this machine)

| Field | Value |
|-------|--------|
| Email | `preeti@example.com` |
| Password | `DeerFlow2026!` |

Change password later in Settings if you want.

## Why setup page failed

- First-time **setup** needed an admin account with a **real-looking email** (not `@local` / `@test`).
- Setup is **done** on the API (`needs_setup: false`).
- Use **Login** → then **Workspace** chat box at the bottom.

## Models

- Tencent HY3 (OpenRouter free)  
- Nemotron 3 Nano (OpenRouter free)

## Restart services

```bash
cd ~/Desktop/Grok-Agent/deer-flow
make stop
make dev
```
