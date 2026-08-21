#!/usr/bin/env python3
"""Export Grok CLI sessions to Obsidian vault as Markdown project chats."""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

VAULT = Path.home() / "Documents" / "Obsidian_AI_Memory"
SESSIONS = Path.home() / ".grok" / "sessions" / "%2FUsers%2Fpreetijhawar"
OUT_CHATS = VAULT / "02-Chats" / "Grok-CLI"
OUT_PROJ = VAULT / "01-Projects"

SKIP_MARKERS = (
    "<user_info>",
    "<system-reminder>",
    "<executing_actions",
    "You are Grok",
    "You are an AI coding assistant",
)

PROJECT_RULES = [
    ("Fashion-Catalogue-Global-Indian", ["catalogue", "lookbook", "fashion", "jaipur", "prompt pack", "indian appeal", "gemma"]),
    ("Mac-Cleanup-Chrome", ["clean up", "chrome", "filmora", "memory", "hung"]),
    ("Local-AI-Ollama-Gemma", ["ollama", "gemma", "llama", "open webui", "localhost"]),
    ("Agent-Setup-Codex-Grok", ["codex", "take over", "4.5", "main agent"]),
    ("Video-Editing-Workflow", ["video", "ffmpeg", "reel", "filmora"]),
    ("Migration-New-Machine", ["new machine", "conversation be there", "move", "obsidian", "memory", "ingest"]),
]


def extract_text(content) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for c in content:
            if isinstance(c, dict):
                if c.get("text"):
                    parts.append(c["text"])
            elif isinstance(c, str):
                parts.append(c)
        return "\n".join(parts)
    return str(content)


def clean_user_text(t: str) -> str:
    t = t.strip()
    m = re.search(r"<user_query>\s*(.*?)\s*</user_query>", t, re.S)
    if m:
        return m.group(1).strip()
    if any(t.startswith(s) or s in t[:80] for s in SKIP_MARKERS):
        return ""
    return t


def clean_assistant_text(t: str) -> str:
    t = t.strip()
    if not t or t.startswith("{") and "tool" in t[:100]:
        return ""
    t = re.sub(r"<xai[^>]*>.*?</xai[^>]*>", "", t, flags=re.S)
    if t.startswith("Tool ") or t.startswith("Function:"):
        return ""
    return t.strip()


def slug(s: str, n: int = 60) -> str:
    s = re.sub(r"[^\w\s\-]+", "", s, flags=re.U)
    s = re.sub(r"\s+", "-", s.strip())[:n].strip("-")
    return s or "untitled"


def main() -> None:
    OUT_CHATS.mkdir(parents=True, exist_ok=True)
    OUT_PROJ.mkdir(parents=True, exist_ok=True)
    projects = {name: [] for name, _ in PROJECT_RULES}
    projects["General"] = []
    index_rows = []

    if not SESSIONS.exists():
        print("No sessions at", SESSIONS)
        return

    for sess_dir in sorted(SESSIONS.iterdir()):
        if not sess_dir.is_dir():
            continue
        hist = sess_dir / "chat_history.jsonl"
        if not hist.exists():
            continue
        meta = {}
        sp = sess_dir / "summary.json"
        if sp.exists():
            try:
                meta = json.loads(sp.read_text())
            except Exception:
                pass
        title = meta.get("generated_title") or meta.get("session_summary") or sess_dir.name
        sid = meta.get("info", {}).get("id", sess_dir.name)
        created = (meta.get("created_at") or "")[:10]
        updated = (meta.get("last_active_at") or meta.get("updated_at") or "")[:10]
        model = meta.get("current_model_id") or "grok"
        nmsg = meta.get("num_chat_messages") or 0

        turns = []
        for line in hist.read_text(errors="ignore").splitlines():
            try:
                o = json.loads(line)
            except Exception:
                continue
            typ = o.get("type") or o.get("role") or ""
            text = extract_text(o.get("content"))
            if typ == "user":
                u = clean_user_text(text)
                if u:
                    turns.append(("user", u))
            elif typ == "assistant":
                a = clean_assistant_text(text)
                if a and len(a) > 20:
                    turns.append(("assistant", a))
        if not turns:
            continue

        blob = " ".join(t for _, t in turns).lower() + " " + title.lower()
        assigned = "General"
        for pname, kws in PROJECT_RULES:
            if any(k in blob for k in kws):
                assigned = pname
                break

        fname = f"{created or 'undated'}_{slug(title)}_{sid[:8]}.md"
        fpath = OUT_CHATS / fname
        yaml = f"""---
type: chat
source: grok-cli
platform: xAI Grok CLI
session_id: {sid}
title: "{title.replace('"', '')}"
created: {created}
updated: {updated}
model: {model}
messages: {nmsg}
project: {assigned}
tags:
  - chat
  - grok
  - xai
  - grok-cli
---
"""
        body = [yaml, f"# {title}\n"]
        body.append(
            f"> Source: **Grok CLI (xAI)** · Session `{sid[:13]}…` · {created} → {updated} · model `{model}`\n"
        )
        body.append(f"**Project:** [[{assigned}]]\n\n---\n")
        for role, text in turns:
            label = "**You**" if role == "user" else "**Grok**"
            if len(text) > 8000:
                text = text[:8000] + "\n\n…*(truncated)*"
            body.append(f"### {label}\n\n{text}\n")
        fpath.write_text("\n".join(body), encoding="utf-8")
        projects[assigned].append((title, fname, created, len(turns)))
        index_rows.append((created, title, assigned, fname, len(turns)))
        print("wrote", fname)

    for pname, chats in projects.items():
        ppath = OUT_PROJ / f"{pname}.md"
        lines = [
            "---",
            "type: project",
            f"title: {pname}",
            "tags:",
            "  - project",
            "---",
            "",
            f"# {pname.replace('-', ' ')}",
            "",
            "| Date | Chat | Turns |",
            "|------|------|-------|",
        ]
        for title, fname, created, n in sorted(chats, key=lambda x: x[2] or ""):
            lines.append(f"| {created} | [[{fname[:-3]}\\|{title}]] | {n} |")
        if not chats:
            lines.append("| — | *(none yet)* | — |")
        ppath.write_text("\n".join(lines) + "\n", encoding="utf-8")

    idx = [
        "---",
        "type: index",
        "title: Grok CLI Chat Index",
        "---",
        "",
        "# Grok CLI — Chat Index",
        "",
        f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"Total chats: {len(index_rows)}",
        "",
        "| Date | Title | Project | Turns | File |",
        "|------|-------|---------|-------|------|",
    ]
    for created, title, assigned, fname, n in sorted(index_rows, key=lambda x: x[0] or ""):
        idx.append(f"| {created} | {title} | [[{assigned}]] | {n} | [[{fname[:-3]}]] |")
    (OUT_CHATS / "INDEX.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    print("Done.", len(index_rows), "chats →", OUT_CHATS)


if __name__ == "__main__":
    main()
