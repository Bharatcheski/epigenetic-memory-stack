# Master Tool & Skill List – Basic Curated Version
**Curated by CTO | May 13, 2026**

**CTO Notes on Curation:**
- Xiaomi edge layer: Already present in prior versions. Explicitly confirmed and retained in the Edge section with current recommendations.
- New alternatives added: DeepSeek-V4 series (long-context MoE), Crawl4AI (local Firecrawl alternative), VS Code Agents (dev co-pilot), Qwen-Agent (Alibaba framework synergy).
- Overall curation: Stripped project-specific branding and workflows. Focused on core composable components for a local-first agent stack. Prioritized Hermes as brain, LiteLLM as central router/gateway, local Ollama inference on external drive, self-healing browser tools, and clean integration points (MCP where applicable). Removed duplicates and low-value entries. Kept focus on practical, production-viable tools with clear status and notes.
- Philosophy: Local-first where possible, minimal recurring cost, high composability, self-improving capabilities.

---

## 1. Core Agent Frameworks & Brains

**Claw Ecosystem Note**: The "Claw" family (OpenClaw and its forks) provides various agent frameworks. For our low-cost, local-first stack we primarily use **OpenClaw (OG)** as the core self-hosted automation engine. Other variants exist for specific needs (hosted, security-focused, ultra-light) but are deprioritized here unless needed.

| Tool / Framework          | Type                          | Primary Role                              | Current Status     | Notes / Integration |
|---------------------------|-------------------------------|-------------------------------------------|--------------------|---------------------|
| Hermes Agent v0.12.0     | Self-improving multi-agent   | Main orchestrator + learning loop + Kanban | Primary Brain     | Native multi-agent Kanban; strong MCP support |
| OpenClaw (OG)            | Full agent framework         | Automation, posting, execution            | Core              | Good MCP compatibility; main Claw representative in stack |
| DeerFlow 2.0             | Sandboxed super-agent        | Long-horizon research, coding, pipelines  | Heavy execution   | LangGraph-based; callable as sub-agent |
| Browser-Harness          | Self-healing CDP browser     | Browser control with live self-editing    | Recommended       | Agent edits helpers.py; excellent with Hermes |
| PydanticAI               | Type-safe framework          | Structured outputs & orchestration        | Supporting        | Useful for validation layers |
| Qwen-Agent               | Alibaba agent framework      | Tool calling, code interpreter, browser   | Supporting        | Strong synergy with CoPaw ecosystem |
| Accomplish.ai            | Desktop computer-use agent   | File, terminal, browser automation        | Supporting        | MCP filesystem + browser tools |

**Claw Variants (for reference)**: KiloClaw (hosted/zero-ops), NanoClaw (security-first/isolated), PicoClaw/ZeroClaw/TinyClaw (ultra-light forks). These are available but not core to our minimal low-cost setup.

---

## 2. Local Inference & Models (External Drive Recommended)

| Model / Runtime              | Type                  | Recommended Role                     | Quant / Variant       | Status              | Notes |
|------------------------------|-----------------------|--------------------------------------|-----------------------|---------------------|-------|
| Ollama (external drive)     | Local runtime        | All local inference                  | —                     | Base engine        | Point OLLAMA_MODELS to external SSD |
| Qwen3.6-35B-A3B             | Sparse MoE           | Vision, agentic reasoning, multimodal| ~3B active            | Primary recommendation | Excellent tool calling + multimodal |
| Gemma 4b (E4B)              | Small dense          | Speed, routing, quick tasks          | 4B-class              | Speed layer        | Fast and efficient |
| DeepSeek-V4-Flash / Pro     | Long-context MoE     | Heavy synthesis, long multi-step     | V4-Flash preferred    | Long-context option| Strong 1M context; watch for GGUF |
| Gemma 4 (larger variants)   | Dense                | Tool calling, formatting             | Q4/Q5                 | Supporting         | — |

**Router Layer**: LiteLLM (self-hosted) recommended as the central gateway between agents and models (local first, with optional cloud fallbacks).

---

## 3. Routers & Gateways

| Tool              | Type                  | Role                                      | Recommendation     | Notes |
|-------------------|-----------------------|-------------------------------------------|--------------------|-------|
| LiteLLM (self-hosted) | Proxy / Router     | Central intelligent routing, fallback, logging, budget | Primary hub       | Best for hybrid local + cloud setups |
| OpenRouter        | Aggregator            | Access to 300+ models                     | Creative / testing fallback | Pay-per-token |
| Nvidia NIM        | Hosted (free tier)    | MiniMax M2.7, Kimi, GLM-5 (free credits)  | Free creative fallback | Currently generous free tier |
| Fireworks AI      | High-throughput       | Fast agentic workloads                    | Optional           | — |

---

## 4. Browser & Scraping Tools

| Tool                  | Type                          | Role                                      | Recommendation      | Notes |
|-----------------------|-------------------------------|-------------------------------------------|---------------------|-------|
| **Browser Use**       | MCP + Desktop app             | Primary browser agent in Cursor + cookie-sync Chromium | **Primary (Cursor)** | MCP: `uvx browser-use --mcp` in `~/.cursor/mcp.json`; Desktop: `/Applications/Browser Use.app` |
| Browser-Harness      | Self-healing CDP             | Live self-editing browser automation     | Secondary for complex tasks | Agent writes missing functions itself |
| **cua-driver** (MCP)  | Native CDP                   | Exact Chrome tab control in Cursor       | Cursor complement   | Paired with browser-use |
| MolmoWeb (Ai2)       | Screenshot-based visual      | Pixel-level visual browser control       | Strong visual layer | Robust against UI changes |
| Playwright           | Headless browser             | Structured automation & scraping         | Reliable base       | `~/Desktop/Grok-Agent/playwright-setup` |
| Crawl4AI             | LLM-powered crawler          | Clean structured output from web         | Modern local alternative to Firecrawl | Fully self-hosted option |
| Firecrawl            | Web scraping API             | Structured Markdown/JSON from pages      | Supporting          | Self-hosted version available |

**Removed from stack:** UI-TARS Desktop / `ui-tars-browser` MCP — requires paid HF GPU or 16GB+ RAM for local VLM.

---

## 5. Video & Media Generation Tools

| Tool                     | Type                     | Role                                      | Recommendation     | Notes |
|--------------------------|--------------------------|-------------------------------------------|--------------------|-------|
| ComfyUI + custom nodes   | Node-based workflow      | Local text/image-to-video, custom models | Primary local engine | Highly flexible; supports custom LoRAs |
| CutClaw                  | Agentic video editor     | Music-synced Shorts from raw footage     | Strong for editing | Self-improving editing loop |
| LTX-2.3                  | Video generation         | Looping UGC video                        | Supporting         | — |
| HyperFrames              | HTML-native video        | Fast chat-driven video                   | Supporting         | — |

---

## 6. Automation, Integration & Utility Tools

| Tool              | Type                     | Role                                      | Notes |
|-------------------|--------------------------|-------------------------------------------|-------|
| n8n (self-hosted) | Workflow automation     | Triggers, funnels, orchestration glue    | Docker-friendly |
| gws CLI           | Google Workspace CLI    | Drive, Sheets, Gmail, Calendar control   | Official Google tool |
| ShopifySync       | E-comm utility          | Product & inventory sync                 | Custom skill example |

---

## 7. Edge / On-Device Layer

| Platform          | Recommended Models          | Role                              | Status |
|-------------------|-----------------------------|-----------------------------------|--------|
| Xiaomi (Android) | Bonsai 8B, Qwen 3.5 Flash  | On-device inference, field tasks | Active |
| iPhone           | Bonsai 8B                  | High-speed on-device             | Active |

**Note**: Xiaomi edge layer has been included and confirmed.

---

## 8. Memory & Knowledge Tools

| Tool                     | Type                  | Role                                      | Notes |
|--------------------------|-----------------------|-------------------------------------------|-------|
| Obsidian + MCP           | Knowledge graph       | Long-term memory + graph              | Primary |
| Custom Karpathy-style KB | External brain        | Structured ingest/query/lint pipeline | Works well with Hermes curator loop |

---

## 9. Development & IDE Tools

| Tool              | Type               | Role                                      | Notes |
|-------------------|--------------------|-------------------------------------------|-------|
| VS Code Agents    | IDE-native agent  | Coding, refactoring, workflow building  | Excellent local Ollama backend support |
| LM Studio         | Desktop GUI       | Easy model management & local server    | Useful for quick testing |

---

**Summary Recommendation (as CTO)**

- **Brain**: Hermes v0.12 (multi-agent capable)
- **Router**: LiteLLM (self-hosted)
- **Inference**: Local Ollama (Qwen3.6-35B-A3B primary + Gemma 4b for speed) on external drive
- **Browser**: Browser Use (Cursor MCP + Desktop) + Playwright + cua-driver
- **Video**: ComfyUI ecosystem + CutClaw
- **Automation**: n8n + gws CLI
- **Edge**: Xiaomi + iPhone supported

This basic curated list focuses on the core building blocks discussed. All components are chosen for local operation where feasible, high composability via MCP/LiteLLM, and practical agentic workflows.

Full file saved at: `/home/workdir/artifacts/Master_Tool_Skill_List_Basic_Curated.md`

If you want me to expand any section, add Docker Compose examples, specific integration prompts, or further adjustments, just let me know. Ready for the next iteration.