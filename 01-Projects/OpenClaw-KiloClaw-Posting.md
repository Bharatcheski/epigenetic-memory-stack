---
type: project
title: OpenClaw posting + KiloClaw takeover
updated: 2026-07-18
tags: [openclaw, kiloclaw, posting, channels]
status: kilocode-plugin-on; need API key from user
---

# OpenClaw + KiloClaw takeover

## Done (2026-07-18)

| Step | Status |
|------|--------|
| User signed up KiloClaw | ✅ (user) |
| `@openclaw/kilocode-provider` plugin | ✅ installed, enabled |
| Gateway running | ✅ port 18789 |
| Model catalog `kilocode/kilo/auto` | ✅ listed (auth **no** until key) |
| Key helper | `~/.openclaw/add-kilo-key.sh` |
| Hosted dashboard | https://app.kilo.ai/claw |
| Local dashboard | `openclaw dashboard` |
| Identity note | `~/.openclaw/workspace/KILOCLAW-TAKEOVER.md` |

## You (one minute) — paste Kilo API key

1. Browser: [app.kilo.ai](https://app.kilo.ai) → **API Keys** → create key  
2. Terminal:
```bash
~/.openclaw/add-kilo-key.sh
```
That sets `KILOCODE_API_KEY`, primary model `kilocode/kilo/auto`, restarts gateway.

## Hosted KiloClaw (cloud agent)

In https://app.kilo.ai/claw after login:
1. Wait for VM if provisioning  
2. Connect **Telegram** (recommended first)  
3. Paste identity from `KILOCLAW-TAKEOVER.md`  
4. Test: “Reply OK and list your tools”

## Local post path

```bash
openclaw channels login --channel telegram   # or whatsapp
openclaw message send --target <id> --message "test"
```

## Roles

| Tool | Role |
|------|------|
| **Grok** | Local brain / files |
| **Hermes** | Secondary + CuaDriver |
| **Browser Use** | Cookie browser |
| **OpenClaw local** | Channel post + hands (gateway) |
| **KiloClaw cloud** | Always-on hosted OpenClaw |
| **Kilo Gateway** | 500+ models for OpenClaw (`kilocode/*`) |
