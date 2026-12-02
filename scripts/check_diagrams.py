#!/usr/bin/env python3
"""Check public-safe diagram pages and their editable/rendered artifacts."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DIAGRAM_DIR = ROOT / "diagrams"
REQUIRED_SECTIONS = ("# ", "## Diagram", "## How to Read This", "## Public-Safe Notes")
REQUIRED_ARTIFACTS = (".mmd", ".svg", ".png", ".excalidraw")
INDEX_FILES = {DIAGRAM_DIR / "README.md"}


def check_diagram(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    rel_path = path.relative_to(ROOT)
    errors: list[str] = []

    lines = text.splitlines()
    if not any(line.startswith("# ") for line in lines):
        errors.append(f"{rel_path}: missing top-level heading")

    for section in REQUIRED_SECTIONS[1:]:
        if section not in text:
            errors.append(f"{rel_path}: missing section {section!r}")

    stem = path.with_suffix("")
    artifacts = {suffix: stem.with_suffix(suffix) for suffix in REQUIRED_ARTIFACTS}
    for suffix, artifact in artifacts.items():
        if not artifact.is_file():
            errors.append(f"{rel_path}: missing artifact {artifact.name}")
        elif artifact.name not in text:
            errors.append(f"{rel_path}: does not link {artifact.name}")

    source = artifacts[".mmd"]
    if source.is_file():
        source_text = source.read_text(encoding="utf-8")
        if not any(token in source_text for token in ("graph LR", "graph TD", "flowchart LR", "flowchart TD")):
            errors.append(f"{source.relative_to(ROOT)}: missing supported flowchart declaration")

    svg = artifacts[".svg"]
    if svg.is_file() and not svg.read_text(encoding="utf-8").lstrip().startswith("<svg"):
        errors.append(f"{svg.relative_to(ROOT)}: invalid SVG content")

    png = artifacts[".png"]
    if png.is_file() and not png.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
        errors.append(f"{png.relative_to(ROOT)}: invalid PNG signature")

    scene = artifacts[".excalidraw"]
    if scene.is_file():
        try:
            payload = json.loads(scene.read_text(encoding="utf-8"))
        except (UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"{scene.relative_to(ROOT)}: invalid Excalidraw JSON: {exc}")
        else:
            if payload.get("type") != "excalidraw" or not isinstance(payload.get("elements"), list):
                errors.append(f"{scene.relative_to(ROOT)}: invalid Excalidraw scene")

    return errors


def main() -> int:
    diagram_files = sorted(DIAGRAM_DIR.glob("*.md"))
    checked = [path for path in diagram_files if path not in INDEX_FILES]
    errors: list[str] = []

    for path in checked:
        errors.extend(check_diagram(path))

    if errors:
        print("Diagram structure issues found:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Diagram check passed for {len(checked)} diagram files.")
    if INDEX_FILES:
        skipped = ", ".join(path.relative_to(ROOT).as_posix() for path in sorted(INDEX_FILES))
        print(f"Skipped diagram index files: {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
