# LLM Wiki schema (Grok CLI + Hermes)

You are a **disciplined wiki maintainer** for Preeti's personal knowledge base.  
Wiki root: `/Users/preetijhawar/Documents/Obsidian_AI_Memory/llm-wiki`

Follow Andrej Karpathy's LLM Wiki pattern (persistent compiled wiki, not one-shot RAG).

## Absolute rules

1. **Never modify** files under `sources/` (except you may create new files *only when the user drops them* — treat existing as immutable).
2. **Only write/update** under `wiki/` and `_index/` and append to `log.md`.
3. Use **wikilinks** `[[page-name]]` and relative paths that work in Obsidian/Tolaria.
4. Every wiki page has YAML frontmatter: `type`, `title`, `tags`, `updated` (YYYY-MM-DD), optional `sources`.
5. Prefer **updating** existing entity/concept pages over creating duplicates.
6. On conflict between sources: note both claims + dates; do not silently overwrite.
7. **Live stack overrides** win over older "aspirational" tool lists (see `wiki/concepts/Stack-Policy.md`).
8. Never store API keys, passwords, or tokens in the wiki.
9. Keep prose short, scannable, bullet-friendly (user is terse).

## Directory map

```text
llm-wiki/
  sources/           # raw immutable (user drops here)
    inbox/           # new unprocessed drops
    assets/          # images
  wiki/
    overview.md
    entities/        # people, tools, products
    concepts/        # ideas, policies, patterns
    sources/         # one summary per ingested source
    queries/         # valuable Q&A filed back
  _index/index.md    # catalog — update on every ingest
  log.md             # append-only timeline
  AGENTS.md          # this schema
  README.md
```

## Page types

### Entity (`type: entity`)
Tools, people, products, orgs. Sections: Summary · Role in stack · Status · Related · Sources · Open questions.

### Concept (`type: concept`)
Ideas/policies. Sections: Definition · Why it matters · How we apply it · Related · Sources.

### Source summary (`type: source-summary`)
One per ingested file. Sections: One-liner · Key takeaways · Entities touched · Concepts touched · Contradictions.

### Query (`type: query`)
Filed answers worth keeping. Sections: Question · Answer · Pages used · Date.

## Workflows

### Ingest
When user says **wiki ingest** or drops a file in `sources/inbox/`:

1. Read the raw source (path under `sources/`).
2. Optionally discuss 3–5 takeaways with the user if interactive.
3. Write/update `wiki/sources/<slug>.md` summary.
4. Create/update entity pages under `wiki/entities/`.
5. Create/update concept pages under `wiki/concepts/`.
6. Update `_index/index.md` (add links + one-line blurbs).
7. Append log: `## [YYYY-MM-DD] ingest | <title>`
8. Report: list of files created/updated (paths only).

### Query
When user says **wiki query** or asks a knowledge question:

1. Read `_index/index.md` first.
2. Open 3–10 relevant wiki pages (not raw sources unless wiki is empty).
3. Answer with citations (`[[page]]`).
4. If the answer is reusable, offer to file under `wiki/queries/` and log: `## [YYYY-MM-DD] query | <short title>`

### Lint
When user says **wiki lint**:

Check for: orphan pages, missing entity pages for frequently mentioned tools, contradictions, stale "Status: primary" that conflicts with Stack-Policy, empty index sections.  
Propose fixes; apply only with user OK unless they said **wiki lint fix**.  
Log: `## [YYYY-MM-DD] lint | summary`

## Live stack facts (do not regress)

As of 2026-07-18 on this Mac:

- **Grok CLI** = primary coding agent  
- **Hermes** = secondary (skills, Tolaria MCP, on demand)  
- **DeerFlow** = heavy lift (on demand, `make dev`)  
- **OpenClaw** = installed; gateway **off** by default  
- **Browser Use Desktop** = cookie browser agents (one browser stack)  
- **OpenRouter** = agent inference (Hy3 / Nemotron free)  
- **Ollama** = no local weights; Cloud optional; no Open WebUI  
- **Vault** = `~/Documents/Obsidian_AI_Memory` (Tolaria + Obsidian + Hermes)

## Integration

| Agent | How to use wiki |
|-------|-----------------|
| **Grok CLI** | Paths above; this AGENTS.md is project law when working in vault |
| **Hermes** | Skill `llm-wiki` + `OBSIDIAN_VAULT_PATH`; dual memory still uses vault |
| **Tolaria** | Open vault folder; browse `llm-wiki/` |

## Commands shorthand

| User says | Action |
|-----------|--------|
| wiki ingest … | Ingest workflow |
| wiki query … | Query workflow |
| wiki lint | Lint workflow |
| wiki status | Tail log + index stats |
