---
type: project
title: OpenClaw live + nodes terminal share + weekly 25% limit heads-up
updated: 2026-07-21
tags: [openclaw, nodes, terminal, limits, alerts]
status: live
---

# OpenClaw live + nodes + weekly limit heads-up

## OpenClaw brought to life

| Piece | Status | How |
|-------|--------|-----|
| Gateway | LaunchAgent `ai.openclaw.gateway` · port **18789** | `openclaw gateway start` |
| Node host (terminal share) | LaunchAgent `ai.openclaw.node` · **Preeti-Mac-Terminal** | `openclaw node start` |
| Browser plugin | CDP managed browser | `openclaw browser start` |
| Dashboard | http://127.0.0.1:18789/ | `openclaw dashboard` |
| One-shot revive | | `openclaw-live` |

### Terminal share via **nodes** (not “NPUs”)

This Mac runs a **node host** so the gateway can invoke system/terminal commands on it:

```bash
openclaw nodes status          # should show Preeti-Mac-Terminal paired + connected
openclaw chat                  # local TUI / terminal UI
openclaw message send …        # after a channel is linked
```

If pairing breaks after identity change:

```bash
openclaw devices list
openclaw devices approve --latest
openclaw nodes pending
openclaw nodes approve <requestId>
```

Exec profile: `tools.exec.mode = auto` (coding).

## Weekly limit heads-up (25% remaining)

**Policy:** alert when **remaining ≤ 25%** of each configured limit, plus milestones at **25 / 50 / 75% used**.  
Uses **macOS notification + terminal bell** (Glass sound).

| Path | Purpose |
|------|---------|
| `~/.grok/limits/weekly-limits.json` | caps + used values |
| `limits-check` | run check now |
| `ai.grok.weekly-limits` LaunchAgent | every **6h** + at login |
| Hermes `bell_on_complete` | **true** (task-done bell) |

```bash
# edit used amounts when you know them
nano ~/.grok/limits/weekly-limits.json

# force check + probe OpenClaw tokens
limits-check --write
```

Tracked limits (edit `used`/`cap` as needed):

- OpenRouter weekly budget (USD)
- Higgsfield monthly credits (150)
- OpenClaw session tokens (**auto-probed**)
- Grok weekly quota (% proxy — set manually)
- Kilo credits (% proxy — set manually)

**You still update manual rows** (no public API for Grok weekly wipe). When you see SuperGrok usage, set e.g. `"used": 70` on `grok_weekly_quota` so the next check can fire at 75% / 25% remaining.

## Related

- [[OpenClaw-KiloClaw-Posting]]
- [[Playwright-Setup]]
- [[Hands-OpenClaw-BrowserUse]]
