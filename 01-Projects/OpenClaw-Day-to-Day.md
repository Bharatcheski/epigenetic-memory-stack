---
type: project
title: OpenClaw day-to-day + Nous skill maintain
updated: 2026-07-21
tags: [openclaw, nous, hermes, skills, daily]
status: live
---

# OpenClaw day-to-day

## Start the day
```bash
openclaw-day          # gateway + node + browser + dashboard + flash model
openclaw chat         # terminal UI
# or Control UI already opened by openclaw-day
```

## Maintain Nous → OpenClaw skills
Hermes (Nous Research) ships ~100 skills under `~/.hermes/skills`.  
OpenClaw **workspace** links a curated day-to-day set:

```bash
openclaw-maintain-skills
```

| Slug (OpenClaw workspace) | Source (Hermes/Nous) |
|---------------------------|----------------------|
| openclaw-ops | ai-agents/openclaw-ops |
| computer-use | computer-use |
| obsidian-notes | note-taking/obsidian |
| llm-wiki | llm-wiki |
| xurl-social | social-media/xurl |
| github-* | github/* |
| plan-work / systematic-debugging | software-development/* |
| higgsfield-creative / stack | creative/higgsfield* |
| himalaya-email | email/himalaya |
| … | see script |

Higgsfield **personal** skills stay in `~/.openclaw/skills` (from `~/.agents/skills`).

Weekly LaunchAgent: `ai.openclaw.maintain-skills` (every 7 days).

## Day-to-day roles
| Need | Use |
|------|-----|
| Chat / tasks / gateway | **OpenClaw** (`openclaw chat` / dashboard) |
| Coding deep work | **Grok** (medium effort) |
| Cookie browser (Meta, IG) | **Browser Use** + Chrome profiles |
| Anonymous scrape / research tabs | `openclaw browser` |
| Shell hands on this Mac | Node **Preeti-Mac-Terminal** |

## Token thrift (already wired)
- Default OpenClaw model: **flash** free
- `route-query` / `limits-check` → flash bucket at **≤25% remaining**
- Grok: medium reasoning

## Channels (next when you want posting)
```bash
openclaw channels login --channel telegram
# then owner:
# openclaw config set commands.ownerAllowFrom '["telegram:YOUR_ID"]'
```

## Files
- Workspace: `~/.openclaw/workspace/` (USER, TOOLS, HEARTBEAT, memory/)
- Maintain script: `~/Desktop/Grok-Agent/scripts/openclaw-maintain-skills.sh`
- CLI: `openclaw-day` · `openclaw-maintain-skills` · `openclaw-live`
