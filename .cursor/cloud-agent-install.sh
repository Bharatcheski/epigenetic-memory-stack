#!/usr/bin/env bash
# Idempotent Cloud Agent bootstrap for the Tolaria / Obsidian AI Memory vault.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VAULT_LINK="${HOME}/Documents/Obsidian_AI_Memory"
SKILL_ROOT="${HOME}/.cursor/skills/llm-wiki"

log() { printf '[install] %s\n' "$*"; }

log "Repository root: ${REPO_ROOT}"

# Map the Mac vault path used by existing scripts to this checkout.
mkdir -p "${HOME}/Documents"
if [ -L "${VAULT_LINK}" ] || [ -e "${VAULT_LINK}" ]; then
  current_target="$(readlink -f "${VAULT_LINK}" 2>/dev/null || true)"
  if [ "${current_target}" != "${REPO_ROOT}" ]; then
    ln -sfn "${REPO_ROOT}" "${VAULT_LINK}"
    log "Updated vault symlink → ${REPO_ROOT}"
  else
    log "Vault symlink already points at repository"
  fi
else
  ln -sfn "${REPO_ROOT}" "${VAULT_LINK}"
  log "Created vault symlink → ${REPO_ROOT}"
fi

export VAULT_ROOT="${REPO_ROOT}"

# Core CLI tooling for vault scripts and wiki maintenance.
if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required but not installed" >&2
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  log "Installing jq for JSON checks"
  sudo apt-get update -qq
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq jq
fi

# Grok Build CLI (xAI) — https://github.com/xai-org/grok-build
export PATH="${HOME}/.grok/bin:${PATH}"
if ! command -v grok >/dev/null 2>&1; then
  log "Installing Grok Build CLI from https://x.ai/cli/install.sh"
  curl -fsSL https://x.ai/cli/install.sh | bash
  export PATH="${HOME}/.grok/bin:${PATH}"
else
  log "Grok Build CLI already installed ($(grok --version 2>&1 | head -1))"
fi

if command -v grok >/dev/null 2>&1; then
  log "Grok Build: $(grok --version 2>&1 | head -1) — repo https://github.com/xai-org/grok-build"
  log "Auth: set XAI_API_KEY or run 'grok login --device-code' for headless/TTY use"
else
  log "Warning: grok binary not on PATH after install"
fi

# Shallow clone of grok-build for agent reference (skills, AGENTS.md patterns, docs).
GROK_BUILD_REF="${REPO_ROOT}/.cursor/grok-build"
if [ ! -d "${GROK_BUILD_REF}/.git" ]; then
  log "Cloning xai-org/grok-build (depth 1) for reference"
  git clone --depth 1 https://github.com/xai-org/grok-build.git "${GROK_BUILD_REF}"
else
  log "grok-build reference already at ${GROK_BUILD_REF}"
fi

# Optional: install the upstream llm-wiki skill for ingest/query/lint helpers.
if [ ! -d "${SKILL_ROOT}/scripts" ]; then
  log "Installing llm-wiki skill (codex target)"
  tmpdir="$(mktemp -d)"
  git clone --depth 1 https://github.com/sdyckjq-lab/llm-wiki-skill.git "${tmpdir}/llm-wiki-skill"
  mkdir -p "${HOME}/.cursor/skills"
  bash "${tmpdir}/llm-wiki-skill/install.sh" \
    --platform codex \
    --target-dir "${SKILL_ROOT}"
  rm -rf "${tmpdir}"
else
  log "llm-wiki skill already installed at ${SKILL_ROOT}"
fi

# Ensure expected vault folders exist.
for dir in 04-Inbox 02-Chats/ChatGPT 02-Chats/Grok-CLI 90-Templates; do
  mkdir -p "${REPO_ROOT}/${dir}"
done

# Validate Python tooling.
python3 -m py_compile "${REPO_ROOT}"/scripts/*.py
log "Python scripts compile cleanly"

log "Install complete"
