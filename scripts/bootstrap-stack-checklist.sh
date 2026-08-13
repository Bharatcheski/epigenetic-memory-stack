#!/usr/bin/env bash
# Non-destructive stack status for this Mac or future M4 8GB.
# Usage: bash ~/Documents/Obsidian_AI_Memory/scripts/bootstrap-stack-checklist.sh
set -euo pipefail

ok()   { printf "  [OK]  %s\n" "$*"; }
miss() { printf "  [..]  %s\n" "$*"; }
warn() { printf "  [!!]  %s\n" "$*"; }

echo "=== STACK STATUS $(date '+%Y-%m-%d %H:%M') ==="
echo "Host: $(scutil --get ComputerName 2>/dev/null || hostname)"
echo "Chip: $(sysctl -n machdep.cpu.brand_string 2>/dev/null || echo unknown)"
echo "RAM:  $(( $(sysctl -n hw.memsize) / 1024 / 1024 / 1024 )) GB"
echo

echo "-- Core CLI --"
command -v brew    >/dev/null && ok "brew"    || miss "brew"
command -v ffmpeg  >/dev/null && ok "ffmpeg"  || miss "ffmpeg"
command -v python3 >/dev/null && ok "python3" || miss "python3"
command -v grok    >/dev/null && ok "grok"    || miss "grok"
command -v codex   >/dev/null && ok "codex"   || miss "codex"
command -v ollama  >/dev/null && ok "ollama"  || miss "ollama"

echo
echo "-- Apps --"
[[ -d /Applications/Ollama.app ]]      && ok "Ollama.app"      || miss "Ollama.app"
[[ -d /Applications/Open\ WebUI.app ]] && ok "Open WebUI.app"  || miss "Open WebUI.app"
[[ -d /Applications/Chromium.app ]]    && ok "Chromium.app"    || miss "Chromium.app"
[[ -d /Applications/Discord.app ]]     && ok "Discord.app"     || miss "Discord.app"
[[ -d /Applications/Google\ Chrome.app ]] && ok "Chrome.app"   || miss "Chrome.app"

echo
echo "-- Vault / skill records --"
VAULT="$HOME/Documents/Obsidian_AI_Memory"
for f in \
  "00-Agent/SKILL-SET.md" \
  "00-Agent/GROK-AGENT-PROFILE.md" \
  "01-Projects/STACK-BUILD.md" \
  "01-Projects/Migration-New-Machine.md" \
  "HOME.md"
do
  [[ -f "$VAULT/$f" ]] && ok "$f" || miss "$f"
done

echo
echo "-- Local AI --"
if command -v ollama >/dev/null; then
  ollama list 2>/dev/null || warn "ollama list failed"
else
  miss "ollama not installed"
fi
code300=$(curl -sf -o /dev/null -w "%{http_code}" --connect-timeout 1 http://127.0.0.1:3000/ 2>/dev/null || echo down)
code8080=$(curl -sf -o /dev/null -w "%{http_code}" --connect-timeout 1 http://127.0.0.1:8080/ 2>/dev/null || echo down)
echo "  Open WebUI :3000 → $code300"
echo "  Open WebUI :8080 → $code8080"

echo
echo "-- HF / secrets hygiene --"
[[ -d "$HOME/.cache/huggingface/hub" ]] && ok "HF cache present" || miss "HF cache"
[[ -f "$HOME/.cache/huggingface/token" ]] && ok "HF token file" || miss "HF token (optional)"
# warn if venv under Documents
if find "$HOME/Documents" -maxdepth 5 -type d \( -name '.venv' -o -name 'node_modules' -o -name '.open-webui-venv' \) 2>/dev/null | head -5 | grep -q .; then
  warn "venv/node_modules still under Documents (iCloud risk)"
  find "$HOME/Documents" -maxdepth 5 -type d \( -name '.venv' -o -name 'node_modules' -o -name '.open-webui-venv' \) 2>/dev/null | head -5
else
  ok "no shallow venv/node_modules under Documents"
fi

echo
echo "Done. See: $VAULT/01-Projects/STACK-BUILD.md"
