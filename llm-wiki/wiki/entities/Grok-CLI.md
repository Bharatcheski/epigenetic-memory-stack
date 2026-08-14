---
type: entity
title: Grok CLI
tags: [entity, stack]
updated: 2026-07-18
role: Primary coding/ops agent on Mac
status: Primary
---

# Grok CLI

**Summary:** xAI **Grok Build** terminal agent. Files, shell, fashion, stack ops. Shares vault with Hermes/Tolaria.

| Item | Value |
|------|--------|
| GitHub | https://github.com/xai-org/grok-build |
| Product | https://x.ai/cli |
| Install | `curl -fsSL https://x.ai/cli/install.sh \| bash` |
| Binary | `~/.grok/bin/grok` |
| Auth | `grok login` or `XAI_API_KEY` (headless: `grok login --device-code`) |
| Cloud reference | `.cursor/grok-build/` (shallow clone, docs + skill patterns) |
| Vault export | `scripts/export_grok_cli_chats.py` → `02-Chats/Grok-CLI/` |

## Role in stack
Primary coding/ops agent on Mac; optional in Cloud Agent VMs when `XAI_API_KEY` is set.

## Status
Primary (Mac) · available in Cloud Agent after `bash .cursor/cloud-agent-install.sh`

## Related
- [[wiki/overview]] · [[concepts/Stack-Policy]]

## Open questions
- None yet
