---
type: project
title: Token routing — Grok medium + flash 25% bucket
updated: 2026-07-21
tags: [tokens, routing, flash, openclaw, hermes, litellm]
status: live
---

# Token-optimised routing

## Goals
1. **Grok 4.5 medium** default (not high) — saves reasoning tokens  
2. **Do not overrun** weekly buckets  
3. When **remaining ≤ 25%** on any tracked limit → **FLASH bucket only**  
4. **Query-based** model tier selection  

## Grok
```toml
# ~/.grok/config.toml
[models]
default = "grok-4.5"
default_reasoning_effort = "medium"

[session]
auto_compact_threshold_percent = 75
```
This session: run `/effort medium` if still on high.

## Tiers
| Tier | When | OpenClaw / OpenRouter | max_tokens |
|------|------|------------------------|------------|
| **flash** | short/status/simple OR budget flash mode | `poolside/laguna-xs-2.1:free` | 1024 |
| **standard** | normal coding | `openrouter/free` / `hy3:free` | 4096 |
| **heavy** | architecture / multi-agent | `openrouter/auto` | 8192 — **blocked in flash bucket** |

## Commands
```bash
route-query "your question"          # pick tier
route-query --json "..."             # machine readable
route-query --apply-openclaw "..."   # set OpenClaw default to routed model
route-query --mode                   # budget ok vs flash
limits-check --write                 # probe + switch flash if remaining≤25%
```

## Files
- `~/.grok/limits/routing.json` — tiers + keywords  
- `~/.grok/limits/budget-mode.json` — live ok/flash  
- `~/.grok/limits/weekly-limits.json` — caps/used  
- `~/Desktop/Grok-Agent/scripts/route-query.py`  
- `~/Desktop/Grok-Agent/scripts/weekly-limits-check.py`  

## OpenClaw (live)
- **Primary:** flash `openrouter/poolside/laguna-xs-2.1:free`  
- **Fallbacks:** free → hy3 → nano → auto (last resort)  
- Aliases: `flash` `free` `hy3` `nano`

## Hermes
- model `tencent/hy3:free`  
- `reasoning_effort: medium`  
- `max_turns: 40`  
- fallback flash free model  

## LiteLLM aliases
`flash` · `nano` · `free-router` · `hy3` · `free` · `auto`

## Update usage so 25% trip works
Edit `used` in `weekly-limits.json` (OpenRouter $, Grok %, Kilo %). OpenClaw tokens auto-probed.
