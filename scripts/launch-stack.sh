#!/usr/bin/env bash
# Launch local agent stack apps (one at a time on 8GB; M4 can run more)
set -euo pipefail

echo "==> Playwright smoke"
pw-smoke || true

echo "==> LiteLLM router (port 4000)"
~/.litellm/start.sh || true

echo "==> Desktop apps"
open -a "Browser Use" 2>/dev/null || true
open -a "LM Studio" 2>/dev/null || true
open -a Tolaria "${OBSIDIAN_VAULT_PATH:-$HOME/Documents/Obsidian_AI_Memory}" 2>/dev/null || true
open -a Obsidian "${OBSIDIAN_VAULT_PATH:-$HOME/Documents/Obsidian_AI_Memory}" 2>/dev/null || true

echo "==> Stack launched. In LM Studio: download a model → Server tab → Start Server (:1234)"
echo "==> In Browser Use: Settings → pick Codex or Anthropic provider"
echo "==> LiteLLM: http://127.0.0.1:4000"
