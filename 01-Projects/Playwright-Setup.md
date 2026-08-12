---
type: project
title: Playwright setup (Node + Python + OpenClaw CDP)
updated: 2026-07-21
tags: [playwright, browser, openclaw, browser-use]
status: installed-and-smoke-tested
---

# Playwright setup

Full path: `~/Desktop/Grok-Agent/playwright-setup` · README there.

## Done 2026-07-21

| Item | Status |
|------|--------|
| Node Playwright smoke | ✅ example.com screenshot |
| Python venv Playwright 1.61.0 | ✅ smoke ok |
| CLI helpers `pw-smoke` `pw-open` `pw-python` | ✅ `~/.local/bin` |
| CDP attach script → OpenClaw :18800 | ✅ |
| OpenClaw browser plugin | ✅ doctor OK |
| Browser Use + Hermes apps | launched |
| Login tabs (@phdcornerhub / Kilo / Meta) | opened for user |

## You still do

1. Finish **X @phdcornerhub** login in Chrome Profile 6  
2. Finish **Kilo** login → then `~/.openclaw/add-kilo-key.sh`  
3. Finish **Meta** login in Chrome Default if needed  
4. In Browser Use: cookie-sync from **Profile 6** when working PhDcorner  

## Commands

```bash
pw-smoke
pw-open https://example.com
openclaw browser doctor
pw-python ~/Desktop/Grok-Agent/playwright-setup/bin/pw_attach_openclaw.py https://example.com
```

## Related

- [[Browser-Use-Profiles]]
- [[OpenClaw-KiloClaw-Posting]]
- [[Hands-OpenClaw-BrowserUse]]
