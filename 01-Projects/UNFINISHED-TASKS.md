---
type: project
title: Unfinished tasks (living plan)
updated: 2026-07-18
tags:
  - plan
  - todo
  - stack
---

# Unfinished tasks

Stack: [[STACK-BUILD]] · Mini: [[MINI-STACK]] · Hermes: [[Hermes-Takeover]] · OpenRouter: [[OpenRouter-Grok-Link]]

## Done recently

| Item | Status |
|------|--------|
| OpenRouter → Hermes + Grok helpers | ✅ |
| Hermes Desktop + computer use tools | ✅ (Screen Recording OK) |
| GitHub CLI login (`Bharatcheski`) | ✅ |
| NymphaCohera build published (private repo) | ✅ see below |
| Book 1 Plants MCQ + subjective PDFs | ✅ |
| Grade 6 Plant Reproduction MCQ + subjective | ✅ started |
| Grok-Agent Desktop folder | ✅ |

## GitHub / Hugging Face

| # | Task | Status |
|---|------|--------|
| GH1 | **GitHub** post NymphaCohera build | ✅ repo `nymphacohera-biology` (private) |
| GH2 | Make repo **public** if you want open sharing | ⬜ |
| GH3 | Add GitHub Actions / release tags | ⬜ optional |
| HF1 | **Hugging Face** token + `hf auth login` | ⬜ **you create token** |
| HF2 | Optional: create HF Space / dataset for books | ⬜ after HF1 |
| HF3 | Wire `HF_TOKEN` into Hermes | ⬜ with HF1 script |

**HF connect (when you have token):**
```bash
mkdir -p ~/.cache/huggingface
echo 'hf_YOUR_TOKEN' > ~/.cache/huggingface/token
chmod 600 ~/.cache/huggingface/token
bash ~/Desktop/Grok-Agent/scripts/hf-connect.sh
```
Do **not** paste the token into chat.

## Still pending — stack

| # | Task | Status |
|---|------|--------|
| 1 | OpenRouter **credits** for paid models (free models work) | ⬜ optional |
| 2 | **xAI key** in Hermes (second provider) | ⬜ optional |
| 3 | Postiz deploy on **Railway** | ⬜ |
| 4 | Wire OpenRouter → Postiz | ⬜ |
| 5 | Open WebUI `:3000` smoke chat | ⬜ |
| 6a | **browse.sh** site skills (as needed) | ⬜ free CLI via Hermes |
| 6 | Browser harness on Chromium | ⬜ complements browse.sh |
| 7 | OpenClaw full use as system hands | ⏸ parked for **M4** (installed; gateway off) |
| 8 | Rotate OpenRouter key (was pasted in chat) | ⬜ recommended |

## Media / fashion

| # | Task | Status |
|---|------|--------|
| 9 | Suno + mux lookbook reels | ⬜ |
| 10 | Meta city Saved Audience confirm | ⬜ |
| 11 | First media buy test | ⬜ |
| 12 | IG/X → Postiz | ⬜ |
| 13 | rclone → Google Drive backup | ⬜ |

## NymphaCohera Biology

| # | Task | Status |
|---|------|--------|
| 14 | Book 1 remaining 22-part sections (theory, lab, etc.) | ⬜ |
| 15 | Full subjective model answers C/E/F | ⬜ |
| 16 | Grade 6 reproduction expand (MCQ 101–200, theory, …) | ⬜ |
| 17 | Next topic after plants/reproduction | ⬜ |

## Share / agents

| # | Task | Status |
|---|------|--------|
| S1 | Full OpenClaw/TikTok share transcript paste | ⬜ partial |
| S2 | Decide long-term local UI mix | Hermes live; Atomic/OpenClaw later |

## Related
- [[STACK-BUILD]] · [[Railway-OpenRouter-Postiz]] · [[NymphaCohera-Biology]] · [[HuggingFace-Takeover]]

## Pending — media / automation / edge (from tool lists)

| # | Item | Status | Notes |
|---|------|--------|-------|
| A1 | **n8n** | ⬜ **next** | Automation hub; workflows for Postiz, IG/X, WhatsApp bridges |
| A2 | **gws CLI** | ⬜ after n8n | Google Workspace / GWS CLI automation |
| A3 | **MolmoWeb (Ai2)** | ⬜ later | Visual/screenshot browser control — after browser-use settled |
| A4 | **ComfyUI ecosystem** | ⬜ later | Local video/image gen (heavy; prefer M4 16GB) |
| A5 | **CutClaw** | ⬜ later | Agentic video editor; pairs with ComfyUI |
| A6 | **Xiaomi edge** | ⬜ later | On-device / edge models (Bonsai etc.) |
| A7 | **iPhone support** | ⬜ later | Mobile control / Shortcuts / agent channel |

**Priority:** n8n first (automation). Do not install ComfyUI+CutClaw+MolmoWeb+n8n same day on 8GB.

## Higgsfield — Cinematic Studio / Director Suite (started 2026-07-19)

| # | Task | Status | Notes |
|---|------|--------|-------|
| H1 | Install Higgsfield CLI (`npm i -g @higgsfield/cli`) | ✅ | v1.1.19 at ~/.local/bin/higgsfield; aliases hf, higgs |
| H2 | `higgsfield auth login` (browser OAuth) | ✅ | design@pritij.com |
| H3 | Select workspace | ✅ | Private (23843f7c…), basic plan, 150 credits/mo |
| H4 | Install Higgsfield skills (`npx skills add higgsfield-ai/skills -y -g`) | ✅ | 7 skills in ~/.hermes/skills (symlinks to ~/.agents/skills); PromptScript type |
| H5 | Register Higgsfield MCP in Hermes config | ⚠ | saved disabled; needs `hermes mcp login higgsfield` (OAuth) — optional, CLI path preferred |
| H6 | **Set up consistency (soul refs) for storyboard** | ⬜ **in progress** | need from user: (a) character name + 5–20 ref images folder path, (b) location description. Then: `higgsfield soul-id create --name <X> --soul-cinematic --image …` + `soul-id wait`, `cinematic_studio_soul_location` for set |
| H7 | Generate storyboard proof shot | ⬜ | use `cinematic_studio_3_5` or `3_0` with `multi_shots`+`multi_prompt` (shot sequence). Cost-check first vs 150 credits |
| H8 | Assemble storyboard doc (PDF/HTML) in vault | ⬜ | after frames generated |

**Key facts:** Cinematic Studio = the "director suite". `multi_shots=true` + `multi_shot_mode=custom` + `multi_prompt[]` = shot-sequence storyboard. Soul refs keep actor + location consistent. Workflows: cinematic_studio_3_0 / _video_3_5 (best director controls: camera_style, color_grading, light_scheme) / _video_v2 / _image / _soul_cast / _soul_location / soul_cinema_studio.

**Credit caution:** 150/mo basic. soul-id training + generations consume credits — cost-check before batch.
