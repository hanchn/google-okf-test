#!/usr/bin/env python3
"""Lightweight OKF bundle validator.

Checks the v0.1 essentials used by this example:
- concept markdown files have frontmatter
- each concept has a non-empty type field
- internal markdown links point to an existing file or directory
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote


RESERVED = {"index.md", "log.md"}
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
TYPE_RE = re.compile(r"^type:\s*(.+?)\s*$", re.MULTILINE)


def split_frontmatter(text: str) -> tuple[str, str] | None:
    if not text.startswith("---\n"):
        return None
    marker = "\n---\n"
    end = text.find(marker, 4)
    if end == -1:
        return None
    return text[4:end], text[end + len(marker) :]


def is_external_link(target: str) -> bool:
    return (
        "://" in target
        or target.startswith("#")
        or target.startswith("mailto:")
        or target.startswith("tel:")
        or target.startswith("urn:")
    )


def normalize_link_target(bundle: Path, current_file: Path, raw_target: str) -> Path | None:
    target = raw_target.split("#", 1)[0].strip()
    if not target or is_external_link(target):
        return None
    target = unquote(target)
    if target.startswith("/"):
        return (bundle / target.lstrip("/")).resolve()
    return (current_file.parent / target).resolve()


def validate_bundle(bundle: Path) -> list[str]:
    errors: list[str] = []
    if not bundle.exists() or not bundle.is_dir():
        return [f"Bundle does not exist or is not a directory: {bundle}"]

    markdown_files = sorted(bundle.rglob("*.md"))
    for path in markdown_files:
        rel = path.relative_to(bundle)
        text = path.read_text(encoding="utf-8")

        if path.name not in RESERVED:
            frontmatter = split_frontmatter(text)
            if frontmatter is None:
                errors.append(f"{rel}: missing YAML frontmatter")
            else:
                metadata, _body = frontmatter
                match = TYPE_RE.search(metadata)
                if not match or not match.group(1).strip():
                    errors.append(f"{rel}: missing non-empty type field")

        for match in LINK_RE.finditer(text):
            raw_target = match.group(1)
            target = normalize_link_target(bundle, path, raw_target)
            if target is None:
                continue
            try:
                target.relative_to(bundle.resolve())
            except ValueError:
                errors.append(f"{rel}: link escapes bundle: {raw_target}")
                continue
            if not target.exists():
                errors.append(f"{rel}: broken internal link: {raw_target}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an OKF bundle")
    parser.add_argument("bundle", type=Path, help="Path to the OKF bundle root")
    args = parser.parse_args()

    bundle = args.bundle.resolve()
    errors = validate_bundle(bundle)
    if errors:
        print("OKF validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    markdown_files = sorted(bundle.rglob("*.md"))
    concept_count = sum(1 for path in markdown_files if path.name not in RESERVED)
    reserved_count = len(markdown_files) - concept_count
    print(f"OKF validation passed: {concept_count} concepts, {reserved_count} index/log files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
