#!/usr/bin/env bash
# Bootstrap vault stack on M1 / M4 / M5 Macs
# Usage: bash scripts/bootstrap-machine.sh [m1-bharat-preeti|m4-bharatpreeti|m5-machine-3]

set -euo pipefail

MACHINE="${1:-m4-bharatpreeti}"
VAULT="${OBSIDIAN_VAULT_PATH:-$HOME/Documents/Obsidian_AI_Memory}"
GROK_AGENT="$HOME/Desktop/Grok-Agent"
TOLARIA_MCP="$GROK_AGENT/tolaria-mcp"

echo "==> Machine profile: $MACHINE"
echo "==> Vault: $VAULT"

# --- clone vault if missing ---
if [[ ! -d "$VAULT/.git" ]]; then
  echo "==> Cloning tolaria-vault..."
  gh auth status >/dev/null 2>&1 || { echo "Run: gh auth login"; exit 1; }
  git clone https://github.com/Bharatcheski/tolaria-vault.git "$VAULT"
fi

cd "$VAULT"
git remote add gitlab https://gitlab.com/Bharatcheski/tolaria-vault.git 2>/dev/null || true
git pull --rebase origin main || true
ln -sf "$VAULT" "$HOME/Desktop/tolaria-vault" 2>/dev/null || true

# --- shell env snippet ---
ENV_FILE="$VAULT/scripts/machine-env.sh"
cat > "$ENV_FILE" <<EOF
# Generated for $MACHINE on $(date -u +%Y-%m-%d)
export MACHINE_ID="$MACHINE"
export OBSIDIAN_VAULT_PATH="$VAULT"
export TOLARIA_WORK_PATH="$VAULT"
export TOLARIA_PERSONAL_PATH="$VAULT"
export TOLARIA_GIT_REMOTE=origin
export TOLARIA_GIT_BRANCH=main
EOF
echo "==> Wrote $ENV_FILE — add: source \"$ENV_FILE\" to ~/.zshrc"

# --- Homebrew base ---
if command -v brew >/dev/null; then
  brew install --cask obsidian tolaria 2>/dev/null || true
  brew install git gh node llama.cpp 2>/dev/null || true
fi

case "$MACHINE" in
  m1-bharat-preeti)
    echo "==> M1: skip heavy MLX; use OpenRouter / cloud"
  ;;
  m4-bharatpreeti|m5-machine-3)
    brew install mlx mlx-lm 2>/dev/null || true
  ;;
  *)
    echo "Unknown machine id: $MACHINE"; exit 1
  ;;
esac

# --- tolaria-mcp ---
if [[ -d "$TOLARIA_MCP" ]]; then
  (cd "$TOLARIA_MCP" && npm install && npm run build) || true
else
  echo "==> Clone tolaria-mcp to $TOLARIA_MCP if needed"
fi

# --- cua-driver ---
if [[ ! -x "$HOME/.local/bin/cua-driver" ]]; then
  echo "==> Install cua-driver: see 01-Projects/Computer-Use-Setup.md"
fi

echo "==> Open vault in Obsidian and Tolaria"
open -a Obsidian "$VAULT" 2>/dev/null || true
open -a Tolaria "$VAULT" 2>/dev/null || true

echo "==> Done. See 03-Memory/Machine-Profiles.md and Common-Endpoints.md"
