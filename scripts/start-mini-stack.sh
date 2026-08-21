#!/usr/bin/env bash
# MINI stack for 8GB test laptop: Ollama + optional Open WebUI :3000 only.
# Does NOT start Open WebUI desktop app, harness, or QClaw.
set -euo pipefail

echo "=== MINI-STACK start ==="

# Free memory hint
page=16384
free_pages=$(vm_stat | awk '/Pages free/ {gsub(/\./,"",$3); print $3}')
free_mb=$(( free_pages * page / 1024 / 1024 ))
echo "Approx free RAM: ${free_mb} MB"

# 1) Ollama
if ! curl -sf http://127.0.0.1:11434/ >/dev/null 2>&1; then
  echo "Starting Ollama.app…"
  open -a Ollama
  for _ in $(seq 1 30); do
    curl -sf http://127.0.0.1:11434/ >/dev/null 2>&1 && break
    sleep 1
  done
fi

if curl -sf http://127.0.0.1:11434/api/tags >/dev/null 2>&1; then
  echo "[OK] Ollama http://127.0.0.1:11434"
  curl -sf http://127.0.0.1:11434/api/tags | python3 -c "import sys,json; print('     models:', [m['name'] for m in json.load(sys.stdin).get('models',[])])" 2>/dev/null || true
else
  echo "[FAIL] Ollama not reachable"
  exit 1
fi

# 2) Open WebUI browser server :3000 (skip if very low RAM unless FORCE=1)
START_UI=1
if [[ "${free_mb}" -lt 150 && "${FORCE:-0}" != "1" ]]; then
  echo "[SKIP] Free RAM ~${free_mb}MB < 150. Not starting Open WebUI."
  echo "       Free RAM (quit Discord/Chrome tabs) then re-run, or: FORCE=1 $0"
  START_UI=0
fi

if [[ "$START_UI" == "1" ]]; then
  if curl -sf http://127.0.0.1:3000/ >/dev/null 2>&1; then
    echo "[OK] Open WebUI already up http://127.0.0.1:3000"
  else
    if [[ ! -x "$HOME/open-webui/start.sh" ]]; then
      echo "[SKIP] ~/open-webui/start.sh missing"
    else
      echo "Starting Open WebUI on :3000 (browser only)…"
      nohup "$HOME/open-webui/start.sh" >/tmp/open-webui-mini.log 2>&1 &
      for _ in $(seq 1 45); do
        if curl -sf http://127.0.0.1:3000/ >/dev/null 2>&1; then
          echo "[OK] Open WebUI http://127.0.0.1:3000"
          break
        fi
        sleep 2
      done
      if ! curl -sf http://127.0.0.1:3000/ >/dev/null 2>&1; then
        echo "[FAIL] WebUI did not come up — see /tmp/open-webui-mini.log"
        tail -20 /tmp/open-webui-mini.log 2>/dev/null || true
      fi
    fi
  fi
fi

# 3) Chromium presence (no auto-launch — saves RAM)
if [[ -x /Applications/Chromium.app/Contents/MacOS/Chromium ]]; then
  echo "[OK] Chromium installed (not launched)"
else
  echo "[..] Chromium missing — long-way harness needs it"
fi

# 4) Vault
if [[ -f "$HOME/Documents/Obsidian_AI_Memory/00-Agent/SKILL-SET.md" ]]; then
  echo "[OK] Vault skill set present"
else
  echo "[..] Vault SKILL-SET missing"
fi

echo
echo "MINI ready:"
echo "  Ollama API  http://127.0.0.1:11434"
echo "  Chat UI     http://127.0.0.1:3000   (if started)"
echo "  Model       gemma4:e4b"
echo "  Agent       Grok CLI (this terminal)"
echo "Long way later: browser harness + QClaw + OpenRouter — see STACK-BUILD.md"
echo "=== done ==="
