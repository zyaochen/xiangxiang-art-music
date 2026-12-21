#!/usr/bin/env python3
"""Integrity & privacy checks for 《想想的名画、古典乐与亲子手作馆》."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK_DIR = ROOT / "book"
DATA_DIR = ROOT / "data"

IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
AUDIO_RE = re.compile(r'src="(assets/audio/[^"]+)"')
FORBIDDEN_PATTERNS = (
    re.compile(r"byted\.org|bytedance\.net", re.IGNORECASE),
    re.compile(r"/Users/[a-zA-Z0-9._-]+/"),
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    parser.parse_args()

    errs: list[str] = []
    arts = json.loads((DATA_DIR / "arts.json").read_text(encoding="utf-8"))
    paintings = arts.get("paintings", [])
    music = arts.get("music", [])
    if len(paintings) != 51:
        errs.append(f"Expected 51 paintings, got {len(paintings)}")
    if len(music) != 42:
        errs.append(f"Expected 42 music tracks, got {len(music)}")

    md_files = sorted(BOOK_DIR.glob("*.md"))
    if len(md_files) != 13:
        errs.append(f"Expected 13 markdown files in book/, got {len(md_files)}")

    for md in md_files:
        txt = md.read_text(encoding="utf-8")
        for m in IMG_RE.finditer(txt):
            target = m.group(1)
            if target.startswith(("http://", "https://")):
                errs.append(f"{md.name}: external image URL forbidden: {target}")
            elif not (md.parent / target).exists():
                errs.append(f"{md.name}: broken image ref: {target}")
        for m in AUDIO_RE.finditer(txt):
            target = m.group(1)
            if not (md.parent / target).exists():
                errs.append(f"{md.name}: broken audio ref: {target}")
        for pat in FORBIDDEN_PATTERNS:
            if pat.search(txt):
                errs.append(f"{md.name}: forbidden internal pattern matched")

    if errs:
        for e in errs:
            print("CHECK FAIL:", e, file=sys.stderr)
        return 1
    print(
        f"OK: all {len(md_files)} chapters, {len(paintings)} paintings, {len(music)} music tracks, images, audio, and privacy checks passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
