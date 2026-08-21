#!/usr/bin/env python3
"""Lightweight wiki health check for the llm-wiki folder."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
WIKI_ROOT = REPO_ROOT / "llm-wiki"
INDEX = WIKI_ROOT / "_index" / "index.md"
REQUIRED_SECTIONS = ("## Entities", "## Concepts", "## Source summaries")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end]
    meta: dict[str, str] = {}
    for line in block.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    return meta


def collect_wiki_pages() -> list[Path]:
    pages: list[Path] = []
    for sub in ("wiki/entities", "wiki/concepts", "wiki/topics", "wiki/sources"):
        folder = WIKI_ROOT / sub
        if folder.exists():
            pages.extend(sorted(folder.glob("*.md")))
    return pages


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint llm-wiki structure")
    parser.add_argument("--summary", action="store_true", help="Print one-line summary only")
    args = parser.parse_args()

    issues: list[str] = []
    if not WIKI_ROOT.exists():
        print("wiki root missing", file=sys.stderr)
        return 1

    if not INDEX.exists():
        issues.append("missing _index/index.md")
    else:
        index_text = INDEX.read_text(encoding="utf-8", errors="replace")
        for section in REQUIRED_SECTIONS:
            if section not in index_text:
                issues.append(f"index missing section: {section}")

    pages = collect_wiki_pages()
    missing_frontmatter = 0
    missing_type = 0
    for page in pages:
        text = page.read_text(encoding="utf-8", errors="replace")
        meta = parse_frontmatter(text)
        if not meta:
            missing_frontmatter += 1
            issues.append(f"missing frontmatter: {page.relative_to(WIKI_ROOT)}")
            continue
        if "type" not in meta:
            missing_type += 1
            issues.append(f"missing type: {page.relative_to(WIKI_ROOT)}")

    inbox = WIKI_ROOT / "sources" / "inbox"
    pending = len(list(inbox.glob("*"))) if inbox.exists() else 0

    if args.summary:
        status = "ok" if not issues else "issues"
        print(
            f"wiki-lint: {status}; pages={len(pages)} pending_inbox={pending} issues={len(issues)}"
        )
    else:
        print(f"Wiki pages: {len(pages)}")
        print(f"Pending inbox files: {pending}")
        if issues:
            print("Issues:")
            for issue in issues:
                print(f"  - {issue}")
        else:
            print("No issues found.")

    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
