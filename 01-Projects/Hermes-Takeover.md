---
type: project
title: Hermes Agent takeover
updated: 2026-07-18 (evening)
tags:
  - hermes
  - stack
  - openrouter
  - xai
---

# Hermes takeover

Grok manages Hermes config on this Mac.

| Item | Value |
|------|--------|
| App | `/Applications/Hermes.app` |
| CLI | `~/.local/bin/hermes` v0.18.2 |
| Config | `~/.hermes/config.yaml` (v33) |
| Secrets | `~/.hermes/.env` |
| Role note | `~/.hermes/SOUL.md` |
| Desktop guide | `Desktop/Grok-Agent/notes/HERMES-TAKEOVER.md` |

## Defaults applied
- `model.provider` = `openrouter`
- `model.base_url` = `https://openrouter.ai/api/v1`
- `model.default` = `anthropic/claude-sonnet-4` (not Opus — cheaper on 8GB workflow)

## Keys required (user)
- [ ] `OPENROUTER_API_KEY`
- [ ] optional `XAI_API_KEY` for Grok models in Hermes

## Defaults applied
- `model.provider` = `openrouter`
- `model.base_url` = `https://openrouter.ai/api/v1`
- `model.default` = `anthropic/claude-sonnet-4` (note: Hermes session actually running `tencent/hy3:free` via OpenRouter)
- Computer Use toolset: backend installed + macOS Accessibility + Screen Recording granted (cua-driver 0.8.3, `hermes computer-use doctor` → all green). Toolset enable toggle lives in Hermes app Settings → Tools (config gate, not just binary).

## 2026-07-18 evening — what got wired (Grok + Tolaria + Obsidian)
1. **Grok CLI** (official xAI "Grok Build") installed: `grok 0.2.103` at `~/.grok/bin/grok`. Installer: `https://x.ai/cli/install.sh`. (Note: npm package `grok-cli` by "whitesmith" is an unrelated claude-code proxy shim — NOT the real tool.)
2. **Tolaria** desktop app installed via Homebrew cask (`brew install --cask tolaria`) → `/Applications/Tolaria.app`. Second-brain markdown knowledgebase manager.
3. **tolaria-mcp** server cloned + built at `~/Desktop/Grok-Agent/tolaria-mcp` (Node v22). Registered in Grok as a stdio MCP server:
   - `grok mcp add tolaria --scope user --transport stdio -e TOLARIA_WORK_PATH=~/Documents/Obsidian_AI_Memory -e TOLARIA_DISABLE_GIT_SYNC=true -- node .../tolaria-mcp/dist/index.js`
   - `grok mcp doctor tolaria` → healthy, 7 tools (get_taxonomy, list_notes, read_note, create_note, update_note, capture, delete_note).
4. **Shared second-brain vault**: Hermes now reads/writes `~/Documents/Obsidian_AI_Memory` too. Set `OBSIDIAN_VAULT_PATH` in `~/.hermes/.env` so the Hermes Obsidian skill resolves it. Grok, Tolaria, and Hermes all use the same vault.

## Gotchas
- `tolaria-mcp` npm install flagged 2 vulns (1 moderate, 1 high) in deps — local-only stdio server, low risk, not yet audited.
- Obsidian vault is NOT a git repo → git-sync disabled in MCP to avoid push failures.

## Related
- [[STACK-BUILD]] · [[UNFINISHED-TASKS]] · [[GROK-AGENT-PROFILE]] · [[SKILL-SET]] · [[2026-07-18_OpenClaw-TikTok-Automation-Discussion_2d950316]]
