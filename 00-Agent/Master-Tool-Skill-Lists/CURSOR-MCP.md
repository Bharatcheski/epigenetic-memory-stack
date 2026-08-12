# Cursor MCP — Browser stack (2026-08-08)

**Policy:** Free, local-first on 8GB M1. No paid HF / UI-TARS cloud.

## Active browser MCPs in `~/.cursor/mcp.json`

| Server | Role | Status |
|--------|------|--------|
| **browser-use** | Primary — Puppeteer browser automation in Cursor (`uvx browser-use --mcp`) | ✅ Active |
| **cua-driver** | Native Chrome CDP control (exact tab binding) | ✅ Active |
| higgsfield | Media / TikTok / Higgsfield | ✅ |
| openclaw | OpenClaw gateway MCP | ✅ |
| tolaria | Obsidian memory MCP | ✅ |

## Removed

| Server | Reason |
|--------|--------|
| **ui-tars-browser** (UI-TARS / ByteDance) | Needed paid HF GPU endpoint; screenshot-only on 8GB without cloud VLM |

## Browser Use — three layers

| Layer | Path | Use |
|-------|------|-----|
| **Cursor MCP** | `browser-use` in mcp.json | Agent drives browser inside Cursor chat |
| **Desktop app** | `/Applications/Browser Use.app` | Cookie-synced Chromium; Codex provider |
| **Playwright** | `~/Desktop/Grok-Agent/playwright-setup` | Scripts + OpenClaw CDP attach |

**8GB rule:** Run **one** of Browser Use Desktop / Hermes / heavy Ollama — not all at once.

## Cursor test prompts

```
Use browser-use to open example.com and list the page text.
```

```
Use browser-use to navigate to google.com, search for "browser-use github", and summarize the first result.
```

## Install / repair

```bash
# MCP server (on demand via uvx)
uvx --from 'browser-use[cli]' browser-use --mcp

# Desktop app
open "/Applications/Browser Use.app"

# Playwright smoke
pw-smoke
```

## Related vault notes

- `01-Projects/Browser-Use-Desktop.md`
- `01-Projects/Playwright-Setup.md`
- `01-Projects/Browser-Use-Profiles.md`
