---
type: project
title: Railway — OpenRouter + Postiz
updated: 2026-07-17
status: deploy-guide
tags:
  - railway
  - openrouter
  - postiz
  - social
  - media
---

# Railway stack: OpenRouter + Postiz

**Goal:** Always-on cloud for PRITIJ social scheduling + multi-model AI brain.

| Service | Role |
|---------|------|
| **Postiz** | Open-source social scheduler (Buffer-like) — schedule IG/X/LinkedIn/etc. |
| **OpenRouter** | One API key → many models (for Postiz AI features / agents / apps) |
| **Railway** | Hosts Postiz (+ Postgres + Redis). OpenRouter stays as external SaaS. |

```text
You / Grok creatives  →  Postiz (Railway)  →  Instagram, X, LinkedIn, …
                              ↑
                    OpenRouter API key (env)
                    (AI captions / copilots inside Postiz)
```

OpenRouter is **not** installed on Railway as an app — you put the **API key** into Postiz (or LiteLLM later).

---

## A. OpenRouter (you do — 5 minutes)

1. Open https://openrouter.ai/keys  
2. Sign in → **Create key**  
3. Copy key once (starts with `sk-or-…`)  
4. Optional: set monthly spend limit in OpenRouter dashboard  
5. **Never** paste the key into chat / vault / git  

Keep it for Railway env vars only.

**Test models (cheap):**  
`google/gemma-2-9b-it` · `meta-llama/llama-3.1-8b-instruct` · or whatever Postiz settings accept.

---

## B. Deploy Postiz on Railway (one-click)

### Official templates
- https://railway.com/deploy/postiz  
- Or: https://railway.com/deploy/deploy-postiz  
- Pinned lean image often: `postiz-app:v2.11.3` (Postgres + Redis included)

### Steps
1. Log in to **Railway** (account you opened)  
2. Click **Deploy Postiz** template  
3. Wait for 3 services: **Postiz app · PostgreSQL · Redis**  
4. Open Postiz service → **Settings → Networking → Generate domain**  
5. Note public URL: `https://xxxx.up.railway.app`  
6. Set env vars (template may set most):

| Variable | Value |
|----------|--------|
| `DATABASE_URL` | From Postgres service (auto-linked often) |
| `REDIS_URL` | From Redis service |
| `JWT_SECRET` | Long random string (generate once) |
| `MAIN_URL` / `FRONTEND_URL` / `NEXT_PUBLIC_…` | Your Railway public HTTPS URL |
| OpenRouter / OpenAI-compatible | See section C |

7. **Redeploy** after env changes  
8. Open the public URL → create Postiz admin account  
9. Connect social channels (IG Business, X, etc.)  

**Port note:** Some templates need public port **5000** for Postiz — check template README if site doesn’t load.

---

## C. Wire OpenRouter into Postiz AI

Postiz AI features usually want an **OpenAI-compatible** endpoint.

| Setting | Value |
|---------|--------|
| Base URL | `https://openrouter.ai/api/v1` |
| API Key | Your OpenRouter key |
| Model | Pick one from OpenRouter (e.g. a cheap fast model) |

Where to put it:
- Postiz **Settings → AI** (if UI has fields), **or**
- Railway **Variables** if Postiz uses env such as:
  - `OPENAI_API_KEY` = OpenRouter key  
  - `OPENAI_BASE_URL` / `OPENAI_API_BASE` = `https://openrouter.ai/api/v1`  

Exact variable names can differ by Postiz version — check Postiz docs / Settings after deploy.  
If only one key field exists, set base URL in UI and key in env.

**Optional header for OpenRouter rankings:**  
`HTTP-Referer: https://your-postiz.up.railway.app`  
`X-Title: PRITIJ Postiz`

---

## D. How this fits PRITIJ media stack

| Step | Tool |
|------|------|
| Make reels / stills | Grok + ffmpeg + catalogue (Mac) |
| Schedule & publish | **Postiz on Railway** |
| AI text help | **OpenRouter** inside Postiz |
| Paid boost | Meta Ads (city audiences you create) |
| Local private chat | Ollama on Mac (separate) |

---

## E. Security checklist

- [ ] OpenRouter key only in Railway **Variables** (not committed)  
- [ ] JWT_SECRET unique and long  
- [ ] Postiz admin password strong  
- [ ] Social OAuth apps (Meta/Google) in production mode for YT/IG if required  
- [ ] Railway spend limit set  

---

## F. After deploy — first week

1. Connect **Instagram** + **X** (priority)  
2. Upload one **15s lookbook reel** + caption from Super Grok playbook  
3. Schedule 3 posts (not all at once)  
4. Use OpenRouter only for caption drafts at first (watch cost)  
5. Keep Meta **boost** separate for best organic winners  

---

## G. Optional later on same Railway project

| Add | When |
|-----|------|
| **LiteLLM** | Many apps need one gateway + budgets |
| n8n | Automate “new reel folder → Postiz draft” |
| Webhook | Grok/Mac notifies Postiz via API |

## H. Link to OpenClaw / TikTok plan (2026-07-18)

Postiz = **scheduler**. OpenClaw (from [[2026-07-18_OpenClaw-TikTok-Automation-Discussion_2d950316]]) = **agent/automation** (e.g. TikTok/UGC workflows).  

Plan order: OpenRouter key → Postiz on Railway → later OpenClaw for automation → feed drafts into Postiz or native apps.  
See [[STACK-BUILD]] phases 5–7 · [[UNFINISHED-TASKS]] S1–S5.

---

## Commands / links

| Action | Link |
|--------|------|
| OpenRouter keys | https://openrouter.ai/keys |
| Postiz Railway deploy | https://railway.com/deploy/postiz |
| Postiz docs | https://docs.postiz.com |
| Postiz GitHub | https://github.com/gitroomhq/postiz-app |
| Railway dashboard | https://railway.app/dashboard |

---

## Related

- [[Social-Media-Media-Buying]]  
- [[Meta-City-Audiences]]  
- [[MINI-STACK]]  
- [[STACK-BUILD]]  
