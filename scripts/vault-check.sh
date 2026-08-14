#!/usr/bin/env bash
# Cloud-friendly vault health check (no macOS-only dependencies).
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VAULT_LINK="${HOME}/Documents/Obsidian_AI_Memory"

ok()   { printf '  [OK]  %s\n' "$*"; }
miss() { printf '  [..]  %s\n' "$*"; }
warn() { printf '  [!!]  %s\n' "$*"; }

echo "=== Tolaria Vault Check $(date '+%Y-%m-%d %H:%M') ==="
echo "Host: $(hostname)"
echo "Repo: ${REPO_ROOT}"
echo

echo "-- Vault symlink --"
if [ -L "${VAULT_LINK}" ]; then
  target="$(readlink -f "${VAULT_LINK}")"
  if [ "${target}" = "${REPO_ROOT}" ]; then
    ok "Documents/Obsidian_AI_Memory → ${target}"
  else
    warn "symlink points elsewhere: ${target}"
  fi
else
  miss "Documents/Obsidian_AI_Memory symlink"
fi

echo
echo "-- Core CLI --"
command -v python3 >/dev/null && ok "python3 ($(python3 --version 2>&1))" || miss "python3"
command -v jq      >/dev/null && ok "jq" || miss "jq"
command -v git     >/dev/null && ok "git" || miss "git"
if command -v grok >/dev/null 2>&1; then
  ok "grok ($(grok --version 2>&1 | head -1))"
elif [ -x "${HOME}/.grok/bin/grok" ]; then
  ok "grok (${HOME}/.grok/bin/grok — add ~/.grok/bin to PATH)"
else
  miss "grok (Grok Build CLI — https://github.com/xai-org/grok-build)"
fi
if [ -d "${REPO_ROOT}/.cursor/grok-build" ]; then
  ok ".cursor/grok-build reference clone"
else
  miss ".cursor/grok-build reference clone"
fi

echo
echo "-- Vault entry points --"
for f in HOME.md 00-Agent/SKILL-SET.md 03-Memory/HOW-TO-IMPORT-CHATS.md llm-wiki/AGENTS.md; do
  [ -f "${REPO_ROOT}/${f}" ] && ok "${f}" || miss "${f}"
done

echo
echo "-- Python scripts --"
for script in export_grok_cli_chats.py import_chatgpt_export.py; do
  if python3 -m py_compile "${REPO_ROOT}/scripts/${script}" 2>/dev/null; then
    ok "scripts/${script}"
  else
    miss "scripts/${script}"
  fi
done

echo
echo "-- Wiki --"
if python3 "${REPO_ROOT}/scripts/wiki-lint.py" --summary; then
  ok "wiki-lint"
else
  warn "wiki-lint reported issues (see above)"
fi

echo
echo "-- Chat import smoke test --"
fixture="${REPO_ROOT}/04-Inbox/fixtures/chatgpt-smoke"
if python3 "${REPO_ROOT}/scripts/import_chatgpt_export.py" "${fixture}" >/tmp/vault-chat-import.log 2>&1; then
  ok "ChatGPT import fixture processed"
  if ls "${REPO_ROOT}/02-Chats/ChatGPT/"*Cloud-Agent-smoke-test* >/dev/null 2>&1; then
    ok "imported note present in 02-Chats/ChatGPT"
  else
    warn "import ran but expected note not found"
  fi
else
  warn "ChatGPT import smoke test failed (see /tmp/vault-chat-import.log)"
fi

echo
echo "Done."
