---
type: memory
title: Local Memory Shared Vault
tags: [memory, obsidian, tolaria, bionic, multi-machine]
updated: 2026-08-12
---

# Local memory hub (all agents, all Macs)

**GitHub:** `Bharatcheski/tolaria-vault` (same repo on every machine)

| Machine | Vault root |
|---------|------------|
| **bharatpreeti** (this Mac) | `/Users/bharatpreeti/Documents/Obsidian_AI_Memory` |
| **preetijhawar** (other Mac) | `/Users/preetijhawar/Documents/Obsidian_AI_Memory` |

| Client | How it uses this vault |
|--------|------------------------|
| **Obsidian** | Open vault root as vault on each Mac |
| **Tolaria** | `TOLARIA_WORK_PATH=<vault root on this machine>` |
| **Bionic** | `01-Projects/Bionic-Local-Memory/` (in-repo, not symlinks) |
| **Grok / OpenClaw / Buzz** | `00-Agent/`, `03-Memory/` |

Full sync workflow: [[Multi-Machine-Sync]]
