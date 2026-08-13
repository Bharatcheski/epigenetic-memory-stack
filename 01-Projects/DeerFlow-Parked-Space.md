---
type: project
title: DeerFlow parked — disk reclaimed
updated: 2026-07-18
---

# DeerFlow parked for space (M1 8GB)

**Kept:** source tree, `config.yaml`, `.env` (OpenRouter Hy3/Nemotron), login notes.

**Removed for space:** `node_modules`, `.venv`, `.next`, runtime `.deer-flow` — reinstall deps on M4:

```bash
cd ~/Desktop/Grok-Agent/deer-flow
make install   # or make check && make install
make dev
```

Also removed: `~/Downloads/Browser-Use-arm64.dmg` (app already in Applications).
