---
title: Computer Use (cua-driver) — enabled + verified
updated: 2026-07-18
status: enabled
tags: [computer-use, cua-driver, desktop, macos]
---

# Computer Use backend — ready

`computer_use` toolset is **enabled** in Hermes config and the cua-driver backend is healthy. To actually CALL it, start a NEW Hermes session (tool availability locks at session start — an in-session enable doesn't inject the tool).

## Verification (2026-07-18, `hermes computer-use doctor`)
- cua-driver 0.8.3 on macOS 26.6 arm64 ✅
- Accessibility granted ✅
- Screen Recording granted ✅
- AX trusted + reachable ✅
- ScreenCaptureKit: 1 display shareable ✅

## How to use
- New chat → say "take over browser use, use all my profiles" → drives real Safari/Chrome (with logged-in Meta/FB/IG profiles) in BACKGROUND. Does NOT steal Grok's cursor/focus. No clash with Grok CLI (separate process in Terminal).
- Drives desktop in background; real OS cursor never moves.

## RAM caveat (8GB M1)
Adding cua-driver + real browser on top of Grok + DeerFlow increases pressure (we saw 17GB swap earlier). Free Dropbox/Chrome first if things stall. M4 16GB is the real fix.

## Enabling (if ever needed again)
`hermes tools enable computer_use` (note: toolset name is `computer_use` with underscore, NOT `computer-use`).
