---
type: memory
title: Recreate full stack from GitHub (any Mac)
tags: [memory, github, bootstrap, multi-machine, stack]
updated: 2026-08-13
status: active
---

# Recreate stack from GitHub

**One repo = all machines.** Clone `Bharatcheski/tolaria-vault` and follow this guide to reproduce Obsidian + Tolaria + agent stack on a new Mac.

## Repository

| Item | Value |
|------|-------|
| GitHub | `https://github.com/Bharatcheski/tolaria-vault` |
| Branch | `main` |
| Vault path | `$HOME/Documents/Obsidian_AI_Memory` |
| Desktop shortcut | `$HOME/Desktop/tolaria-vault` (symlink) |
| GitHub account | **Bharatcheski** (`gh auth login`) |

## Quick start (new Mac)

```bash
# 1. Auth
gh auth login

# 2. Clone vault (same path on every Mac)
git clone https://github.com/Bharatcheski/tolaria-vault.git "$HOME/Documents/Obsidian_AI_Memory"
ln -sf "$HOME/Documents/Obsidian_AI_Memory" "$HOME/Desktop/tolaria-vault"

# 3. Pick machine profile
cd "$HOME/Documents/Obsidian_AI_Memory"
bash scripts/bootstrap-machine.sh m1-bharat-preeti    # M1 8GB test laptop
# OR
bash scripts/bootstrap-machine.sh m4-bharatpreeti     # M4 primary
# OR
bash scripts/bootstrap-machine.sh m5-machine-3        # M5 16GB production

# 4. Shell env (add to ~/.zshrc)
source "$HOME/Documents/Obsidian_AI_Memory/scripts/machine-env.sh"

# 5. Stack checklist
bash scripts/bootstrap-stack-checklist.sh

# 6. Open apps
open -a Obsidian "$HOME/Documents/Obsidian_AI_Memory"
open -a Tolaria "$HOME/Documents/Obsidian_AI_Memory"
```

## What lives in the repo (do not lose)

| Area | Path | Purpose |
|------|------|---------|
| Agent identity | `00-Agent/` | Grok profile, skill set, tool lists |
| Projects / stack | `01-Projects/` | STACK-BUILD, browser, OpenClaw, Hermes, Buzz |
| Chat exports | `02-Chats/` | Grok CLI, SuperGrok, ChatGPT |
| Memory / SOPs | `03-Memory/` | Sync, endpoints, machine profiles, **this file** |
| Wiki | `llm-wiki/` | Karpathy-style knowledge base |
| Scripts | `scripts/` | Bootstrap, export chats, endpoints JSON |
| Config templates | `configs/templates/` | Cursor MCP, Grok MCP, env (no secrets) |

## Per-machine wiring (after clone)

### Obsidian + Tolaria

- Open **vault root** as Obsidian vault (not a subfolder).
- Tolaria.app → open same folder.

### Cursor

```bash
# Copy template and adjust $HOME if needed
cp configs/templates/cursor-mcp.json.template ~/.cursor/mcp.json
# Cursor → Cmd+Shift+P → Developer: Reload Window
```

### Grok CLI

```toml
# ~/.grok/config.toml — see configs/templates/grok-tolaria-mcp.toml.template
grok mcp doctor tolaria
```

### Hermes

- Copy Tolaria env from `configs/templates/hermes-tolaria.env.template` into `~/.hermes/.env` (merge, do not overwrite keys).
- `OBSIDIAN_VAULT_PATH` = vault root.

### Grok-Agent folder (not in git — clone/setup separately)

```bash
# tolaria-mcp (required for Tolaria MCP)
cd "$HOME/Desktop/Grok-Agent/tolaria-mcp"  # or clone from github.com/scharf-black/tolaria-mcp
npm install && npm run build
```

Deliverables + scripts: keep `Desktop/Grok-Agent/` on each Mac or sync via separate repo later.

## Git workflow (every machine)

```bash
cd "$HOME/Documents/Obsidian_AI_Memory"
git pull --rebase origin main          # BEFORE work
git status
git add -A && git commit -m "vault: <change>"
git push origin main                   # AFTER work
```

**Rule:** Pull before edit. Push when done. GitHub wins if iCloud disagrees.

## Machine profiles

| ID | User | Chip | RAM | Bootstrap arg |
|----|------|------|-----|----------------|
| `m1-bharat-preeti` | `preetijhawar` | M1 | 8 GB | test laptop |
| `m4-bharatpreeti` | `bharatpreeti` | M4 | — | primary build |
| `m5-machine-3` | `bharatpreeti` | M5 | 16 GB | production |

See [[Machine-Profiles]] · `scripts/common-endpoints.json` · `03-Memory/Machine-Snapshots/`

## Stack docs (read order)

1. [[SKILL-SET]] — what agents can do
2. [[STACK-BUILD]] — full install phases
3. [[MINI-STACK]] — 8GB minimal path
4. [[Multi-Machine-Sync]] — git + iCloud rules
5. [[Common-Endpoints]] — ports, MCP, URLs
6. [[HOW-TO-IMPORT-CHATS]] — ChatGPT / Grok exports

## Secrets (never in vault)

Store only on each Mac:

| Secret | Where |
|--------|--------|
| GitHub | `gh auth login` |
| OpenRouter | `~/.hermes/.env` |
| xAI / Grok API | `~/.grok/` auth |
| HF token | `~/.cache/huggingface/token` |
| OpenClaw gateway | `~/.openclaw/gateway-token.txt` |
| Buzz | Keychain `buzz-desktop/secrets` |

## Snapshot this Mac into vault

```bash
bash scripts/collect-machine-snapshot.sh
git add 03-Memory/Machine-Snapshots/ WORK_LOGS/
git commit -m "vault: machine snapshot $(hostname)"
git push origin main
```

## Related

- [[Migration-New-Machine]]
- [[Local-Memory-Shared-Vault]]
- [[Dual-Memory-Obsidian-Tolaria]]
