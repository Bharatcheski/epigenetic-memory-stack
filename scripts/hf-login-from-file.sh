#!/usr/bin/env bash
# Login Hugging Face CLI using a local token file (do not paste token into chat).
# Usage:
#   1) Put token in ~/.cache/huggingface/token  (one line, chmod 600)
#   2) bash ~/Documents/Obsidian_AI_Memory/scripts/hf-login-from-file.sh
set -euo pipefail

export PATH="${HOME}/.local/bin:${HOME}/Library/Caches/hf-cli-venv/bin:${PATH}"

TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
HF_BIN=""
if command -v hf >/dev/null 2>&1; then HF_BIN="hf"
elif [[ -x "$HOME/Library/Caches/hf-cli-venv/bin/hf" ]]; then HF_BIN="$HOME/Library/Caches/hf-cli-venv/bin/hf"
else
  echo "hf CLI not found. Install first (Grok can re-run HF CLI install)."
  exit 1
fi

if [[ ! -f "$TOKEN_FILE" ]]; then
  echo "Missing $TOKEN_FILE"
  echo "Create a Read token at https://huggingface.co/settings/tokens"
  echo "Then:  echo 'hf_YOUR_TOKEN' > $TOKEN_FILE && chmod 600 $TOKEN_FILE"
  exit 1
fi

TOKEN=$(tr -d ' \n\r\t' < "$TOKEN_FILE")
if [[ -z "$TOKEN" || "$TOKEN" != hf_* ]]; then
  echo "Token file empty or does not look like hf_…"
  exit 1
fi

chmod 600 "$TOKEN_FILE"
# New CLI
if "$HF_BIN" auth login --token "$TOKEN" 2>/dev/null; then
  echo "[OK] hf auth login"
else
  # Fallback older style
  echo "$TOKEN" | "$HF_BIN" login --token "$TOKEN" 2>/dev/null || \
    HUGGING_FACE_HUB_TOKEN="$TOKEN" "$HF_BIN" auth whoami
fi

export HF_TOKEN="$TOKEN"
export HUGGING_FACE_HUB_TOKEN="$TOKEN"
echo "--- whoami ---"
"$HF_BIN" auth whoami 2>/dev/null || "$HF_BIN" whoami 2>/dev/null || true
echo "Token file: $TOKEN_FILE (mode $(stat -f %A "$TOKEN_FILE" 2>/dev/null || stat -c %a "$TOKEN_FILE"))"
echo "Done. Grok can use HF downloads with this token on this Mac."
