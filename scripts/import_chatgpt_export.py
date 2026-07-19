#!/usr/bin/env python3
"""Import official ChatGPT data export into the shared vault (Obsidian + Tolaria).

Usage:
  1. ChatGPT → Settings → Data controls → Export data → download ZIP
  2. Drop ZIP into 04-Inbox/ (or pass path as argv)
  3. python3 import_chatgpt_export.py [path-to.zip-or-folder]

Writes markdown under 02-Chats/ChatGPT/ so Tolaria + Obsidian both see them.
"""
from __future__ import annotations

import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

VAULT = Path.home() / "Documents" / "Obsidian_AI_Memory"
INBOX = VAULT / "04-Inbox"
OUT = VAULT / "02-Chats" / "ChatGPT"
MAX_BODY = 400_000  # hard cap per note


def slug(s: str, max_len: int = 80) -> str:
    s = re.sub(r"[^\w\s\-]+", "", s, flags=re.UNICODE)
    s = re.sub(r"\s+", "-", s.strip())[:max_len].strip("-")
    return s or "untitled"


def ts_to_iso(ts) -> str:
    if ts is None:
        return ""
    try:
        return datetime.fromtimestamp(float(ts), tz=timezone.utc).strftime("%Y-%m-%d")
    except Exception:
        return ""


def extract_messages(conv: dict) -> list[tuple[str, str]]:
    """Return list of (role, text) from a ChatGPT conversation object."""
    mapping = conv.get("mapping") or {}
    # Walk tree by parent/children when present; else dump mapping values
    nodes = []
    for node in mapping.values():
        msg = (node or {}).get("message")
        if not msg:
            continue
        author = ((msg.get("author") or {}).get("role")) or "unknown"
        if author in ("system", "tool"):
            # keep tool short; skip pure system unless content is useful
            pass
        content = msg.get("content") or {}
        parts = content.get("parts")
        text = ""
        if isinstance(parts, list):
            chunks = []
            for p in parts:
                if isinstance(p, str):
                    chunks.append(p)
                elif isinstance(p, dict) and p.get("text"):
                    chunks.append(str(p["text"]))
            text = "\n".join(chunks).strip()
        elif isinstance(content.get("text"), str):
            text = content["text"].strip()
        if not text:
            continue
        if author == "system" and len(text) < 40:
            continue
        create = msg.get("create_time") or (node or {}).get("create_time")
        nodes.append((create or 0, author, text))
    nodes.sort(key=lambda x: x[0] if x[0] is not None else 0)
    return [(a, t) for _, a, t in nodes]


def load_conversations(src: Path) -> list[dict]:
    """Load conversations.json from a zip or extracted folder."""
    if src.is_file() and src.suffix.lower() == ".zip":
        with zipfile.ZipFile(src, "r") as zf:
            names = zf.namelist()
            # find conversations.json (any depth)
            cand = [n for n in names if n.rstrip("/").endswith("conversations.json")]
            if not cand:
                raise SystemExit(
                    f"No conversations.json in {src.name}. "
                    "Is this the official ChatGPT export ZIP?"
                )
            with zf.open(cand[0]) as f:
                data = json.loads(f.read().decode("utf-8", errors="replace"))
    else:
        path = src / "conversations.json" if src.is_dir() else src
        if not path.exists():
            # search one level
            hits = list(src.rglob("conversations.json")) if src.is_dir() else []
            if not hits:
                raise SystemExit(f"conversations.json not found under {src}")
            path = hits[0]
        data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    if isinstance(data, dict) and "conversations" in data:
        data = data["conversations"]
    if not isinstance(data, list):
        raise SystemExit("Unexpected conversations.json shape (expected list)")
    return data


def write_note(conv: dict, idx: int) -> Path | None:
    title = (conv.get("title") or f"ChatGPT conversation {idx}").strip()
    created = ts_to_iso(conv.get("create_time"))
    updated = ts_to_iso(conv.get("update_time"))
    msgs = extract_messages(conv)
    if not msgs:
        return None
    body_parts = []
    for role, text in msgs:
        label = {"user": "You", "assistant": "ChatGPT", "system": "System"}.get(
            role, role
        )
        body_parts.append(f"### {label}\n\n{text}\n")
    body = "\n".join(body_parts)
    if len(body) > MAX_BODY:
        body = body[:MAX_BODY] + "\n\n…[truncated]\n"

    date_part = created or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    fname = f"{date_part}_{slug(title)}_{idx:04d}.md"
    path = OUT / fname
    # avoid overwrite collisions
    n = 1
    while path.exists():
        path = OUT / f"{date_part}_{slug(title)}_{idx:04d}_{n}.md"
        n += 1

    front = f"""---
type: chat
source: chatgpt
platform: chatgpt.com
title: {json.dumps(title)[1:-1]}
created: {created}
updated: {updated}
tags: [chat, chatgpt, import]
---

# {title}

_Imported from official ChatGPT export. Visible in Obsidian + Tolaria (same vault)._

"""
    path.write_text(front + body, encoding="utf-8")
    return path


def find_default_export() -> Path | None:
    candidates: list[Path] = []
    for folder in (INBOX, Path.home() / "Downloads", Path.home() / "Desktop"):
        if not folder.exists():
            continue
        for p in folder.iterdir():
            name = p.name.lower()
            if p.suffix.lower() == ".zip" and any(
                k in name for k in ("chatgpt", "chat-gpt", "openai", "export")
            ):
                candidates.append(p)
            if p.is_dir() and (p / "conversations.json").exists():
                candidates.append(p)
        # also any zip in Inbox
        if folder == INBOX:
            candidates.extend(folder.glob("*.zip"))
    # newest first
    candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0] if candidates else None


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    INBOX.mkdir(parents=True, exist_ok=True)

    if len(sys.argv) > 1:
        src = Path(sys.argv[1]).expanduser().resolve()
    else:
        src = find_default_export()
        if not src:
            print(
                "No ChatGPT export found.\n"
                "1) chatgpt.com → Settings → Data controls → Export data\n"
                "2) Download ZIP → put in:\n"
                f"   {INBOX}\n"
                "3) Re-run:\n"
                f"   python3 {Path(__file__).resolve()}\n"
            )
            sys.exit(2)

    print(f"Source: {src}")
    convs = load_conversations(src)
    written = 0
    skipped = 0
    for i, conv in enumerate(convs, 1):
        path = write_note(conv, i)
        if path:
            written += 1
            print(f"  + {path.name}")
        else:
            skipped += 1
    # folder readme touch
    readme = OUT / "README.md"
    if not readme.exists() or "import_chatgpt_export" not in readme.read_text(
        errors="replace"
    ):
        readme.write_text(
            """---
type: folder-readme
title: ChatGPT chats
---

# ChatGPT chats

Notes imported from official ChatGPT export (or pasted manually).

Re-import:
```bash
python3 ~/Documents/Obsidian_AI_Memory/scripts/import_chatgpt_export.py
```

Open this vault folder in **Tolaria.app** or Obsidian to browse.
""",
            encoding="utf-8",
        )
    print(f"\nDone: {written} notes written → {OUT}")
    if skipped:
        print(f"Skipped empty: {skipped}")
    print("Open vault in Tolaria.app — notes appear automatically.")


if __name__ == "__main__":
    main()
