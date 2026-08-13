---
type: home
title: LLM Wiki (Karpathy-style KB)
tags: [llm-wiki, karpathy, hermes, grok, github]
---

# LLM Wiki — GitHub skill + custom vault

## GitHub (official skill for Hermes)

| Item | Value |
|------|--------|
| Repo | https://github.com/sdyckjq-lab/llm-wiki-skill |
| Install | `bash install.sh --platform hermes` |
| Installed at | `~/.hermes/skills/llm-wiki` |
| Also useful | https://github.com/Astro-Han/karpathy-llm-wiki (Agent Skills) |
| Karpathy idea | https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f |

## Local wiki root (shared Grok + Hermes + Tolaria)

```text
/Users/preetijhawar/Documents/Obsidian_AI_Memory/llm-wiki
```

Marker file for the GitHub skill: **`.wiki-schema.md`** (language: English)

## Commands (Hermes or Grok)

| Say | Action |
|-----|--------|
| 初始化知识库 / init wiki | Use skill init if needed (already seeded) |
| 消化 / wiki ingest | Ingest a source into the wiki |
| 查询 / wiki query | Query the wiki |
| 健康检查 / wiki lint | Lint wiki health |
| wiki status | Log + index |

## Dual schema

1. **GitHub skill** — full ingest/query/lint scripts (`~/.hermes/skills/llm-wiki`)
2. **Custom AGENTS.md** — Preeti live stack overrides + dual-agent rules

Both point at this folder.

## Upstream clones (for upgrades)

```bash
cd ~/Desktop/Grok-Agent/llm-wiki-skill-upstream
git pull
bash install.sh --upgrade --platform hermes
```
