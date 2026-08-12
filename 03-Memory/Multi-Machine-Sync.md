---
type: memory
title: Multi-Machine Sync — Obsidian + Tolaria + GitHub
tags: [memory, sync, github, icloud, obsidian, tolaria, multi-machine]
updated: 2026-08-12
---

# Multi-machine vault sync

**One repo, many Macs.** GitHub is the cross-machine source of truth. iCloud Documents is a local convenience layer on each Mac — always reconcile with git when switching machines.

## GitHub (canonical)

| Item | Value |
|------|--------|
| Repo | `https://github.com/Bharatcheski/tolaria-vault` |
| Branch | `main` |
| Remote | `origin` |

## Per-machine paths

| Machine / user | Vault root | Desktop shortcut |
|----------------|------------|------------------|
| **This Mac** (`bharatpreeti`) | `~/Documents/Obsidian_AI_Memory` | `~/Desktop/tolaria-vault` → symlink to vault |
| **Other Mac** (`preetijhawar`) | `~/Documents/Obsidian_AI_Memory` | (open vault folder directly in Obsidian) |

Paths differ by **username** only — same folder name, same git remote.

## Clients on each Mac

| App | Config |
|-----|--------|
| **Obsidian** | Open **vault root** as vault (not only the Desktop symlink) |
| **Tolaria** | `TOLARIA_WORK_PATH` = vault root on that machine |
| **Cursor / agents** | Clone or open `tolaria-vault`; Cloud Agent uses same GitHub repo |
| **Grok / OpenClaw** | Read `00-Agent/`, `03-Memory/` from vault root |

## Env (per machine — adjust `$HOME`)

```bash
export OBSIDIAN_VAULT_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_WORK_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_PERSONAL_PATH="$HOME/Documents/Obsidian_AI_Memory"
export TOLARIA_GIT_REMOTE=origin
export TOLARIA_GIT_BRANCH=main
# Let Tolaria use git pull/push when configured; or manage git manually:
# export TOLARIA_DISABLE_GIT_SYNC=true
```

## Daily workflow (every machine)

```bash
cd "$HOME/Documents/Obsidian_AI_Memory"
git pull --rebase origin main    # before you start
# … edit in Obsidian / Tolaria / agents …
git status
git add -A && git commit -m "vault: <what changed>"
git push origin main             # after you're done
```

**Rule:** Pull before work, push when finished — especially when another Mac may have edited.

## iCloud + git together

| Layer | Role |
|-------|------|
| **GitHub** | Definitive history; resolves conflicts; works across different usernames |
| **iCloud Documents** | Fast local copy of `Documents/` on each Mac — can race with git |

If iCloud and git disagree, **trust git** after `git pull` and re-open Obsidian.

## New machine setup

```bash
gh auth login
git clone https://github.com/Bharatcheski/tolaria-vault.git "$HOME/Documents/Obsidian_AI_Memory"
ln -sf "$HOME/Documents/Obsidian_AI_Memory" "$HOME/Desktop/tolaria-vault"   # optional
```

Then open the vault in Obsidian and point Tolaria at the same path.

## Cloud Agent

Cursor Cloud Agent environment for `Bharatcheski/tolaria-vault` uses the **same GitHub repo** — edits there become commits/PRs; pull on each Mac to stay current.

## Do not

- Commit symlinks to another user's home path (e.g. `Bionic-Project` → `/Users/preetijhawar/...`)
- Edit the same note on two machines without pulling first
- Store API keys in the vault markdown
