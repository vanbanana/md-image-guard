#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Iterable

IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")


def iter_markdown_files(root: Path) -> Iterable[Path]:
    if root.is_file() and root.suffix.lower() == ".md":
        yield root
        return
    for p in root.rglob("*.md"):
        if p.is_file():
            yield p


def find_broken_images(md_file: Path) -> list[dict]:
    content = md_file.read_text(encoding="utf-8", errors="ignore")
    broken = []
    for i, line in enumerate(content.splitlines(), start=1):
        for m in IMG_RE.finditer(line):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "data:")):
                continue
            raw = target.split("?")[0].split("#")[0]
            candidate = (md_file.parent / raw).resolve()
            if not candidate.exists():
                broken.append({
                    "file": str(md_file),
                    "line": i,
                    "image": target,
                    "resolved": str(candidate),
                })
    return broken


def scan(root: Path) -> list[dict]:
    out: list[dict] = []
    for md in iter_markdown_files(root):
        out.extend(find_broken_images(md))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan markdown and report broken local image links")
    parser.add_argument("path", type=Path, help="Markdown file or root directory")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    broken = scan(args.path)
    if args.json:
        print(json.dumps(broken, ensure_ascii=False, indent=2))
    else:
        if not broken:
            print("✅ 未发现失效本地图片链接")
        else:
            print(f"❌ 发现 {len(broken)} 个失效本地图片链接:")
            for b in broken:
                print(f"- {b['file']}:{b['line']} -> {b['image']}")

    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
