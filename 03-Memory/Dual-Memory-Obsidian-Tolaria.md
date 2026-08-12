---
type: memory
title: Dual Memory — Obsidian + Tolaria + iCloud + GitHub
tags: [memory, obsidian, tolaria, grok, icloud, github]
updated: 2026-08-12
---

# Dual Memory — Obsidian + Tolaria

**One vault**, shared by Obsidian, Tolaria, Grok, and GitHub. Backed by **iCloud Documents**.

## Source of truth

`/Users/bharatpreeti/Documents/Obsidian_AI_Memory`

| Layer | How |
|-------|-----|
| **Obsidian** | Open this folder as vault |
| **iCloud Drive** | Same path via Documents sync |
| **Desktop/tolaria-vault** | Symlink → this vault |
| **Tolaria MCP** | `TOLARIA_*_PATH` → this vault |
| **Grok-Agent** | Hub + `tolaria-mcp` on Desktop |
| **GitHub** | `https://github.com/Bharatcheski/tolaria-vault.git` |

## Env

```bash
export OBSIDIAN_VAULT_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_PERSONAL_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_WORK_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_DISABLE_GIT_SYNC=true
```

## Write policy

| Content | Where |
|---------|--------|
| Stable facts / SOPs | `03-Memory/` |
| Agent profiles | `00-Agent/` |
| Project hubs | `01-Projects/` |
| Chat exports | `02-Chats/` |
| Inbox | `04-Inbox/` |
| **Never** | API keys / passwords in markdown |

## Git

```bash
cd ~/Documents/Obsidian_AI_Memory
git status
git pull origin main
# after edits:
git add -A && git commit -m "vault: update" && git push origin main
```

## Verify

```bash
ls "$OBSIDIAN_VAULT_PATH/HOME.md"
ls ~/Desktop/tolaria-vault/HOME.md
git -C "$OBSIDIAN_VAULT_PATH" remote -v
```
