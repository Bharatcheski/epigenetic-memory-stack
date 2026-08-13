# Creative stack — ChatCut + Kling + Fal (no local model)

**Hardware:** M1 8GB — **no local VLM/video model**. Cursor + cloud APIs only.

## Pipeline

```text
Brief / script (you + Cursor)
        │
        ├─ Fal MCP ────────── image / video / audio models (1000+ endpoints)
        ├─ Higgsfield MCP ─── Kling 3.0 motion_control, generate_video, dubbing, shorts
        ├─ ChatCut MCP ────── timeline edit, captions, export (OAuth)
        └─ browser-use MCP ── web UIs when needed (Fal dashboard, ChatCut editor)
```

## MCP servers in `~/.cursor/mcp.json`

| Server | Role | Auth |
|--------|------|------|
| **higgsfield** | **Kling** (`motion_control`), video gen, voices, shorts | OAuth (Cursor MCP) |
| **fal-ai** | Fal model runs (Flux, Kling on Fal, etc.) | `FAL_KEY` env var |
| **chatcut** | Project edit, import, transcribe, export | OAuth on first use |
| **browser-use** | Browser automation | None (Cursor is the brain) |
| openclaw / tolaria / cua-driver | Agents + memory + native Chrome | Existing |

## Brain (no local fallback)

| Layer | Use |
|-------|-----|
| **Cursor** (this chat) | Orchestration — no 8GB local model required |
| **OpenRouter** | Optional scripts (`~/.config/openrouter/api_key`) |
| ~~Ollama / LM Studio~~ | **Off** on this Mac for video/GUI — RAM too small |

## Kling (via Higgsfield)

| Tool | When |
|------|------|
| `motion_control` | Character image + reference video → Kling 3.0 motion transfer |
| `generate_video` | Text/image-to-video; call `models_explore` if unsure which model |
| `generate_video_batch` | Multiple clips in parallel |
| `jobs_wait` + `show_generation_by_ids` | Poll results |

Example prompt in Cursor:
> *Use Higgsfield motion_control: animate my character still with this dance reference video.*

## Fal

1. Set API key once:
   ```bash
   echo 'YOUR_FAL_KEY' >> ~/.zshrc   # export FAL_KEY=...
   # or uncomment FAL_KEY in ~/.hermes/.env
   ```
2. Restart Cursor after setting `FAL_KEY`.
3. Prompt: *Use fal-ai to generate a 5s vertical video of…*

Docs: https://fal.ai/docs/documentation/setting-up/mcp

## ChatCut

1. **Cursor → MCP → chatcut** → authenticate (OAuth) on first tool call.
2. Start every edit task with: `list_projects` or `create_project` / `target_project`.
3. Import Higgsfield/Fal exports into ChatCut, then caption / trim / export.

Install ref: https://github.com/ChatCut-Inc/agent-plugin

## 8GB rules

- One heavy app at a time (Browser Use Desktop **or** LM Studio **or** long Fal/Higgsfield batch).
- Prefer **Higgsfield batch + jobs_wait** over many single calls.
- Export from ChatCut; don’t keep all raw 4K clips on disk.

## Related vault

- `01-Projects/UNFINISHED-TASKS.md` — Higgsfield CLI/MCP notes
- `CURSOR-MCP.md` — browser MCP layer
