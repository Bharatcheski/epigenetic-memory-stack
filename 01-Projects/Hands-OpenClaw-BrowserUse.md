---
type: project
title: Hands — OpenClaw vs Browser Use
updated: 2026-07-18
---

# Hands (who acts on the computer)

## Active now (until M4)

| Role | Tool | Status |
|------|------|--------|
| **Brain / files / shell** | **Grok CLI** (this chat) | Active |
| **Secondary agent + CuaDriver** | **Hermes** | Active (app + CuaDriver healthy) |
| **Cookie browser hands** | **Browser Use + Codex** | Active |
| **System hands + chat channels + post** | **OpenClaw** (local) | **ON now** for posting; switch off when idle |
| **Hosted OpenClaw** | **KiloClaw** (kilo.ai) | Cloud twin — signup at app.kilo.ai/claw |
| Heavy multi-agent | DeerFlow | Parked for M4 |

## Live (2026-07-18)
- Active day-to-day: **Grok + Hermes + Browser Use**.
- **OpenClaw = switchable**, same idea as turning **WhatsApp** on when you need messaging — not deleted.
- Gateway currently **off** (not loaded; port 18789 refused) to save RAM.
- Prefer full OpenClaw + WhatsApp load on **M4**; on M1 only short sessions if needed.
- CuaDriver: installed, Accessibility + Screen Recording OK.

## Hands detail

| Hand | What it controls | When |
|------|------------------|------|
| **Grok CLI** | Files, shell, vault, build work | Daily primary |
| **Hermes** | Coding/ops agent; desktop via CuaDriver | On when you need agent + desktop |
| **Browser Use + Codex** | Cookie browser (Meta, Amazon, IG…) | Browser tasks |
| **OpenClaw** | Host exec + **channels** (WhatsApp, Telegram, etc.) | **Switch on** only when messaging/hands needed |

## OpenClaw — switch on / off (like WhatsApp)

```bash
export PATH="$HOME/.local/bin:$PATH"

# ON — gateway (needed for channels)
openclaw gateway start
openclaw dashboard          # Control UI; URL must include #token=

# WhatsApp channel (first time: QR link)
openclaw channels login --channel whatsapp
openclaw channels list
openclaw channels status --probe

# OFF — free RAM (default on this M1)
openclaw gateway stop
```

- Exec mode: `tools.exec.mode = auto`
- Model: OpenRouter (`openrouter/auto`)
- Docs: https://docs.openclaw.ai/cli/channels
