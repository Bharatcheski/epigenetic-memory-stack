#!/usr/bin/env python3
"""
Import Gemini chats (Google Takeout, AI Studio exports, or markdown/json pastes) into Tolaria memory vault.

Target: Documents/Obsidian_AI_Memory/02-Chats/Gemini/
"""

import json
import os
import re
import sys
from pathlib import Path

VAULT_ROOT = Path(os.environ.get("OBSIDIAN_VAULT_PATH", Path.home() / "Documents" / "Obsidian_AI_Memory"))
INBOX_DIR = VAULT_ROOT / "04-Inbox"
DEST_DIR = VAULT_ROOT / "02-Chats" / "Gemini"


def sanitize_filename(title: str) -> str:
    clean = re.sub(r'[^\w\s-]', '', title).strip()
    clean = re.sub(r'[-\s]+', '-', clean)
    return clean[:60] or "gemini-chat"


def process_json_chat(data: dict, source_name: str):
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    title = data.get("title") or data.get("name") or source_name
    filename = f"Gemini_{sanitize_filename(title)}.md"
    target_path = DEST_DIR / filename
    
    messages = data.get("messages") or data.get("history") or []
    md_lines = [
        "---",
        "type: chat",
        "source: gemini",
        "platform: gemini.google.com",
        "tags: [chat, gemini, google]",
        f"title: \"{title}\"",
        "---",
        "",
        f"# Gemini Chat: {title}",
        "",
    ]
    
    for msg in messages:
        role = msg.get("role", "User").capitalize()
        content = msg.get("text") or msg.get("content") or ""
        md_lines.append(f"### {role}")
        md_lines.append("")
        md_lines.append(str(content).strip())
        md_lines.append("")
    
    target_path.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"[OK] Ingested: {target_path.relative_to(VAULT_ROOT)}")


def main():
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Scanning for Gemini exports in {INBOX_DIR} and {Path.home() / 'Downloads'}...")
    
    # Process any JSON files matching gemini
    search_dirs = [INBOX_DIR, Path.home() / "Downloads"]
    imported_count = 0
    
    for search_dir in search_dirs:
        if not search_dir.exists():
            continue
        for file_path in search_dir.glob("*gemini*.json"):
            try:
                data = json.loads(file_path.read_text(encoding="utf-8"))
                process_json_chat(data, file_path.stem)
                imported_count += 1
            except Exception as e:
                print(f"[SKIP] Error reading {file_path.name}: {e}")

    # Generate INDEX.md for Gemini chats
    index_file = DEST_DIR / "INDEX.md"
    chat_files = sorted([f for f in DEST_DIR.glob("*.md") if f.name != "INDEX.md"])
    
    index_lines = [
        "---",
        "type: index",
        "title: Gemini Chat Index",
        "tags: [gemini, chats, index]",
        "---",
        "",
        "# Gemini Chat Index",
        "",
        "| Note | Title |",
        "|------|-------|",
    ]
    for chat in chat_files:
        index_lines.append(f"| [[{chat.name}]] | {chat.stem} |")
    
    index_file.write_text("\n".join(index_lines), encoding="utf-8")
    print(f"[OK] Updated Gemini index ({len(chat_files)} chats total) at {index_file.relative_to(VAULT_ROOT)}")


if __name__ == "__main__":
    main()
