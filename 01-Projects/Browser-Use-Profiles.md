---
type: project
title: Browser Use — Chrome profiles map
updated: 2026-07-18
tags: [browser-use, chrome, profiles]
---

# Browser Use + all Chrome profiles

Browser Use Desktop is running as **browser hands**. It cookie-syncs from Chrome into its own Chromium.

## Chrome profiles on this Mac

| Chrome folder | Display name | Email | Use for |
|---------------|--------------|-------|---------|
| `Default` | Preeti | preeti.jhawar@gmail.com | primary personal + Meta/Facebook |
| `Profile 1` | pritij.com | Priti@pritij.com | PRITIJ brand |
| `Profile 5` | pritij.com design | design@pritij.com | design |
| `Profile 9` | pritij.com work | work@pritij.com | work |
| `Profile 13` | pritij.com kashish | kashish@pritij.com | team |
| `Profile 14` | BHARAT / Modstyl | modstylwork@gmail.com | Modstyl fashion work |
| `Profile 7` | Bharat | baurangabadkar@gmail.com | Bharat personal |
| `Profile 4` | moksh | mokshaurangabadkar@gmail.com | family |
| `Profile 6` | phdcorner | cocreateai@phdcorner.com | PhD corner / AI |
| `Profile 8` | russiaagency | russiaagency@gmail.com | agency |
| `Profile 12` | bharat2 | backup4pritijshoots@gmail.com | backup shoots |
| `Profile 18` | Preeti official | preetijhawarofficial@gmail.com | official public |

## Decision (Grok / agent)

| Priority | Profile | Why |
|----------|---------|-----|
| **1 — Primary browser hand** | `Default` · preeti.jhawar@gmail.com | Meta Business Suite, personal, Threads @pritij |
| **2 — Fashion / Modstyl** | `Profile 14` · modstylwork@gmail.com | Brand commerce |
| **3 — PRITIJ work** | `Profile 9` · work@pritij.com | Brand ops |
| **4 — Design** | `Profile 5` · design@pritij.com | Design assets |
| Others | On demand | Family / agency / backup — not always loaded |

## How multi-profile works in Browser Use

1. Open **Browser Use** app (already launched).
2. In Settings / cookie sync, pick the **Chrome profile** to import cookies from.
3. Re-sync when switching brand accounts (Default → Meta; Profile 14 → Modstyl).
4. Do **not** load all 12 profiles at once on 8GB — switch profile per task.

## Run Browser Use

```bash
open -a "Browser Use"
# global shortcut (configured): Cmd+Shift+Space
```

## Hands split

| Hand | Tool |
|------|------|
| Browser (sites, cookies) | **Browser Use Desktop** |
| System (shell, WhatsApp later) | OpenClaw on demand |
| Coding | Grok CLI |

## Note
Agent cannot complete Meta/Facebook password/2FA. Cookie sync from an already-logged-in Chrome profile is the path for Meta Planner.

## Provider (2026-07-18)

User set **Codex** on Browser Use Desktop. Agents run via ChatGPT/Codex subscription or API key in the app Settings.
