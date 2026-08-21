---
type: reference
title: GitLab mirror setup (one-time)
tags: [gitlab, sync, git]
updated: 2026-08-12
---

# GitLab mirror — finish setup

GitHub is live. GitLab remote is configured but needs your login.

## Steps (once)

```bash
glab auth login
# Choose GitLab.com → HTTPS → paste personal access token (api, write_repository)

glab repo create Bharatcheski/tolaria-vault --private --description "Tolaria vault mirror"
# Or create empty repo at https://gitlab.com/new if name taken

cd ~/Documents/Obsidian_AI_Memory
git push -u gitlab main
```

## Ongoing

```bash
git push origin main && git push gitlab main
```

Remote already added: `gitlab` → `https://gitlab.com/Bharatcheski/tolaria-vault.git`
