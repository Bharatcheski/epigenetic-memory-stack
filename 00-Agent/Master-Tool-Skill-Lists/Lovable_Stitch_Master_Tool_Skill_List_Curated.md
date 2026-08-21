# ✅ CURATED MASTER TOOL & SKILL LIST – LOVABLE STITCH AI EMPLOYEE
**As of May 13, 2026 | Curated by CTO (Grok)**

**CTO Curation Notes:**
- **Xiaomi Edge Layer**: Already present in prior versions; explicitly retained and lightly expanded with current on-device options (Bonsai 8B). Confirmed added.
- **New Additions / Alternatives**: 
  - DeepSeek-V4 series (V4-Flash / Pro) – strong long-context MoE alternative for heavy agentic/synthesis tasks.
  - Crawl4AI – modern, LLM-powered, fully local/self-hosted alternative to Firecrawl.
  - VS Code Agents – specialized dev co-pilot for workflow building (ComfyUI, n8n, skills).
  - Qwen-Agent – Alibaba framework synergy with CoPaw / Tongyi ecosystem.
- **Curation Decisions** (as CTO): 
  - Prioritized **local-first + privacy + near-zero recurring cost** for core fashion content engine (Shopify + Reels/Shorts/WhatsApp/IG automation).
  - Made **LiteLLM the central nervous system** (self-hosted router/gateway) – replaces Manifest entirely.
  - **Hermes v0.12** as primary brain with native multi-agent Kanban + ComfyUI skill.
  - Streamlined categories, removed duplicate/outdated entries, added clear integration notes (MCP, LiteLLM hub, Kanban orchestration).
  - Focused on production-ready for end-to-end autonomous pipeline: research → creative (video gen/edit) → post → analytics → learning loop.
  - Kept hybrid fallbacks minimal and optional (Nvidia NIM free tier, OpenRouter for creative bursts only).
- This is the single source of truth for the Lovable Stitch project. All tools are chosen for composability, self-healing where possible, and agentic workflows.

---

## 1. Core Agents & Frameworks

| Tool / Framework              | Type                        | Role in Stack (Curated)                          | Current Status          | Integration Notes |
|-------------------------------|-----------------------------|--------------------------------------------------|-------------------------|-------------------|
| **Hermes Agent v0.12.0**     | Self-improving brain + multi-agent | Primary orchestrator + Curator + Kanban multi-agent | **Primary Brain**      | Native Kanban for parallel sub-agents; ComfyUI skill; MCP hub |
| OpenClaw (OG)                | Full agent framework        | Core posting, automation, native video           | Production core        | Shares MCP skills with Hermes |
| DeerFlow 2.0                 | Sandboxed super-agent       | Heavy/long-horizon research, coding, pipelines   | Heavy execution        | LangGraph-based; can call as sub-agent |
| **Browser-Harness**          | Self-healing CDP browser    | Primary/ specialized self-healing browser control | **Key browser layer**  | Agent edits helpers.py live; works best with Hermes/DeerFlow |
| PydanticAI                   | Type-safe agent framework   | Structured outputs, validation, orchestration    | Supporting             | Type-safe wrappers for skills |
| Qwen-Agent                   | Alibaba agent framework     | Synergy with CoPaw / Tongyi ecosystem            | Supporting             | MCP + code interpreter + browser tools |
| Accomplish.ai                | Desktop computer-use agent  | File/terminal/browser automation on host         | Supporting             | MCP filesystem + browser tools |
| VS Code Agents               | IDE-native dev agent        | Coding co-pilot for workflows (ComfyUI, n8n, skills) | Dev layer             | Local Ollama backend; triggered by Hermes for dev tasks |
| CoPaw (Tongyi / Zhipu)       | Multi-channel claw          | WhatsApp/Telegram/Feishu/DingTalk chat layer     | Multi-channel support  | Native MCP synergy with Qwen-Agent |
| JiuwenClaw / SwarmClaw       | Messaging / bridge          | Chat interfaces + OpenClaw + Hermes bridge       | Reference / supporting | - |

---

## 2. Local Inference & Control Layer (External Drive Priority)

| Component                        | Type                  | Role (Curated)                              | Quant / Variant              | Status          | Notes |
|----------------------------------|-----------------------|---------------------------------------------|------------------------------|-----------------|-------|
| **Ollama + MLX**                 | Local runtime         | All local model inference (external drive)  | —                            | Base engine     | OLLAMA_MODELS pointed to external SSD |
| **Qwen3.6-35B-A3B**              | Vision + Agentic      | Primary vision, trend analysis, agentic, multimodal | 35B total / ~3B active (MoE) | **Primary vision/agentic** | Strong tool calling + multimodal |
| **Gemma 4b (Gemma 4 E4B)**       | Speed / Routing       | Fast daily ops, routing, simple tasks       | 4B-class                     | Speed layer     | Excellent for quick decisions |
| DeepSeek-V4-Flash / Pro          | Long-context MoE      | Heavy synthesis, long multi-step planning   | V4-Flash (recommended)       | Long-context option | Monitor GGUF; excellent 1M context alternative |
| Regular Gemma 4 (larger)         | Fast execution        | Tool calling, formatting                    | Q4/Q5                        | Speed layer     | - |
| OBLITERATUS Gemma 4 E4B          | Uncensored creative   | Edgy hooks, hype, UGC scripts               | Q5_K_M                       | Creative layer  | Optional for creative bursts |
| Open WebUI                       | Chat dashboard        | Central control + multi-model UI            | —                            | Dashboard       | Connected to LiteLLM or direct Ollama |

**CTO Note on Models**: Local Ollama primary. Use Qwen3.6-35B-A3B for most vision/agentic work. Gemma 4b for speed. DeepSeek-V4 when long-context needed. LiteLLM handles intelligent routing + fallbacks.

---

## 3. Skills & Tools (Inside Hermes / OpenClaw / Qwen-Agent / Browser-Harness)

| Skill / Tool                              | Purpose (Curated)                                      | Status     | Integration |
|-------------------------------------------|--------------------------------------------------------|------------|-------------|
| multi-platform-posting-and-media-buying-engine-v4 | Full pipeline: planning → creation → posting → media buying (Shopify + Reels/Shorts/WhatsApp/IG/Pinterest/etc.) | Master workflow | Orchestrated via Hermes Kanban |
| Genviral                                  | TikTok Shop + IG + Lemon8 + Pinterest posting          | Core       | - |
| adobe-automator                           | Multi-page Illustrator lookbooks                       | Core       | - |
| **Browser-Harness**                       | Self-healing browser automation (CDP)                  | **Primary browser** | Agent self-edits helpers.py; domain-skills/ auto-generated |
| MolmoWeb (Ai2)                            | Screenshot-based visual browser control                | Visual layer | Robust to UI changes; parallel with Browser-Harness |
| Playwright / Firecrawl / Crawl4AI         | Structured scraping + JS rendering                     | Scraping layer | Crawl4AI as modern local LLM-powered alternative to Firecrawl |
| ComfyUI Skill                             | Local video/ComfyUI control + workflows                | Active     | Native Hermes v0.12 skill |
| **CutClaw**                               | Agentic long-video → music-synced vertical Shorts editing | Video editing | Music-driven Playwriter → Editor → Reviewer loop |
| HyperFrames (HeyGen)                      | HTML-native video generation                           | Active     | - |
| ShopifySync + gws CLI                     | Product/inventory sync + full Google Workspace control | Active     | gws = official Google Workspace CLI |
| n8n (self-hosted)                         | Media funnels, triggers, orchestration glue            | Active     | Docker; triggers ComfyUI / posting |
| Salesforce Headless 360 MCP (optional)    | CRM + native Slack cards                               | Optional   | Business extension |

---

## 4. Video & Media Generation (Local-First)

| Tool                          | Type                     | Best For (Curated)                     | Notes |
|-------------------------------|--------------------------|----------------------------------------|-------|
| **ComfyUI + Wan2.2 / HunyuanVideo** | Local workflow engine   | High-quality text/image-to-video + custom UGC with your own AI human model (LoRA/IPAdapter) | Primary generation; looping support |
| **CutClaw**                   | Agentic video editor    | Music-synced Shorts from raw/long footage | Self-healing editing loop |
| LTX-2.3 / HyperFrames         | Specialized video       | Looping UGC / HTML-native fast video   | Supporting |
| Luma Dream Machine (Ray)      | Cloud creative (fallback)| High-consistency character + motion    | Optional paid burst only |

**CTO Note**: Core video is 100% local (ComfyUI ecosystem + CutClaw). Your own consistent AI human model for product UGC videos is a key differentiator.

---

## 5. Routers & Cloud Fallbacks (LiteLLM as Hub)

| Router / Platform              | Type                  | Role (Curated)                          | Recommendation | Notes |
|--------------------------------|-----------------------|-----------------------------------------|----------------|-------|
| **LiteLLM (self-hosted)**      | Self-hosted proxy     | Central router, fallback, budget, logging | **Primary hub** | Sits in front of everything; local Ollama first |
| OpenRouter                     | Aggregator            | 300+ models for creative/testing        | Creative fallback | Pay-per-token; use sparingly |
| Nvidia NIM (build.nvidia.com)  | Free tier hosted      | MiniMax M2.7, Kimi, GLM-5 (free credits)| Free creative fallback | Currently generous free tier – good for bursts |
| Fireworks AI                   | High-throughput       | Fast agentic + structured output        | Optional       | - |
| Together AI / Groq             | Direct / low-latency  | Long-context or real-time               | Monitor only   | - |

**CTO Rule**: 95%+ local via LiteLLM → Ollama. Cloud only for creative ideation when local output is insufficient. Never primary.

---

## 6. Edge / Mobile Layer

| Device                  | Models                     | Use Case (Curated)                  | Status |
|-------------------------|----------------------------|-------------------------------------|--------|
| Xiaomi phones (Android) | Bonsai 8B, Qwen 3.5 Flash  | On-device creative, field work, trunk shows, quick prompts | Active |
| iPhone 17 Pro           | Bonsai 8B                  | High tok/s on-device inference      | Active |

---

## 7. Memory & Knowledge Layer

- **Obsidian + MCP** — Long-term memory + knowledge graph (primary)
- **Karpathy-style LLM Knowledge Base** (raw/wiki/outputs + HERMES.md schema) — Compounding external brain, auto-curated by Hermes v0.12
- **Anytype** — Alternative (reference only)

---

## 8. Full End-to-End Workflows (Active)

| Workflow                                      | Purpose (Curated)                                              | Orchestration |
|-----------------------------------------------|----------------------------------------------------------------|---------------|
| viral-content-engine v3.1 (Kanban)            | Daily trend research → creative (ComfyUI/CutClaw) → posting → analytics → learning | Hermes multi-agent Kanban |
| multi-platform-posting-and-media-buying-engine-v4 | Shopify sync → video/UGC → post to Reels/Shorts/WhatsApp/IG/etc. → Drive/Sheets update | Hermes + OpenClaw + n8n + gws |
| llm-knowledge-base-skill                      | Ingest → compile → query → lint (Karpathy)                     | Hermes Curator |
| Browser task workflows                        | Dynamic scraping / UI interaction / form filling               | Browser-Harness + MolmoWeb (self-healing) |

---

**Current Recommended Production Stack (May 13, 2026) – CTO Approved**

- **Brain & Orchestration**: Hermes v0.12 (Kanban + ComfyUI skill) + LiteLLM hub
- **Primary Models (Local)**: Qwen3.6-35B-A3B (vision/agentic) + Gemma 4b (speed) on external drive
- **Browser**: Browser-Harness (self-healing) + MolmoWeb (visual)
- **Video Engine**: ComfyUI (generation + custom human model) + CutClaw (editing)
- **Automation & Posting**: OpenClaw + n8n + gws CLI
- **Memory**: Obsidian + auto-curated Karpathy KB
- **Edge**: Xiaomi + iPhone on-device
- **Cloud Fallback (minimal)**: Nvidia NIM free tier + OpenRouter (creative only)

**Everything stays local-first on external SSD. Zero recurring cost for core operations. Self-improving via Hermes closed loop + Kanban.**

---

**Next Steps (as CTO)**  
1. Pull latest Qwen3.6-35B-A3B + Gemma 4b GGUF to external drive (if not done).  
2. Deploy/upgrade Hermes v0.12 + LiteLLM on your environment.  
3. Add Browser-Harness as sidecar + update HERMES.md with browser task routing.  
4. Test one full Kanban-orchestrated viral-content-engine cycle.  

Reply with your environment details (OS, GPU/VRAM, current Ollama/LiteLLM/Hermes versions) if you want exact copy-paste commands or Docker Compose for the unified stack.

This curated document is now the official reference for the Lovable Stitch project. Let's ship autonomous fashion content at scale. 🦞🦌

---
*Document saved to: /home/workdir/artifacts/Lovable_Stitch_Master_Tool_Skill_List_Curated.md*