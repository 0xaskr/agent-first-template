#!/usr/bin/env python3
"""Check repository-relative Markdown navigation and Skill headers.

This light check is not an architecture or product correctness gate.
No third-party dependencies, no network, no secrets.
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(?<!\\)\[[^\]\n]+\]\(([^)\s]+)(?:\s+["\'][^\n]*?["\'])?\)')

def check():
    errors = []
    files = sorted(ROOT.rglob("*.md"))
    for path in files:
        if any(part in {".git", ".venv", "node_modules"} for part in path.relative_to(ROOT).parts):
            continue
        body = path.read_text(encoding="utf-8")
        # Ignore fenced examples; links inside prose must point to real paths.
        prose = re.sub(r"(?ms)^\s*```[^\n]*\n.*?^\s*```[^\n]*$", "", body)
        for raw in LINK.findall(prose):
            uri = urlsplit(raw)
            if uri.scheme or uri.netloc or not uri.path:
                continue
            dest = (path.parent / unquote(uri.path)).resolve()
            if not dest.is_relative_to(ROOT) or not dest.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken relative path {raw}")
        if path.name == "SKILL.md":
            match = re.match(r"\A---\n(.*?)\n---\n", body, flags=re.S)
            if not match or any(not re.search(r"^" + key + r":\s*\S", match[1], re.M) for key in ("name", "description")):
                errors.append(f"{path.relative_to(ROOT)}: missing skill name/description")
    for required in ("AGENTS.md", "README.md", "ARCHITECTURE.md", "CONTRIBUTING.md", "docs/index.md", "docs/VALIDATION.md"):
        if not (ROOT / required).is_file():
            errors.append(f"missing required entry: {required}")
    return errors, len(files)

if __name__ == "__main__":
    errors, count = check()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    print(f"OK: checked {count} Markdown files and Skill headers")
