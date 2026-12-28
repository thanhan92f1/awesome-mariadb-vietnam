"""awesome-lint style checks for README.md and README.vi.md.

* list items: ``- [Name](https://url) - Description.`` (capitalised, ends with a period)
* table of contents matches the ``##`` headings (GitHub anchors)
* no duplicate URLs in a file, both languages list the same URLs
* sections marked as alphabetical are sorted
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ITEM_RE = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>https://[^)\s]+)\) - (?P<desc>.+)$")
TOC_RE = re.compile(r"^- \[[^\]]+\]\(#(?P<anchor>[^)]+)\)$")
TOC_HEADINGS = {"Contents", "Mục lục"}
UNLISTED = {"Contributing", "Đóng góp"} | TOC_HEADINGS
ALPHABETICAL_MARKERS = ("Managed MariaDB providers", "Vietnamese-specific tools", "Tools")


@dataclass
class Section:
    title: str
    items: list[tuple[str, str]] = field(default_factory=list)  # (name, url)


def github_anchor(title: str) -> str:
    anchor = title.strip().lower()
    anchor = re.sub(r"[^\w\- ]", "", anchor)
    return anchor.replace(" ", "-")


def parse(text: str) -> tuple[list[str], list[Section], list[str]]:
    """Return (toc anchors, sections, errors)."""
    toc: list[str] = []
    sections: list[Section] = []
    errors: list[str] = []
    current: Section | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        if line.startswith("## "):
            current = Section(line[3:].strip())
            sections.append(current)
            continue
        if current is None or not line.startswith("- "):
            continue
        if current.title in TOC_HEADINGS:
            match = TOC_RE.match(line)
            if match:
                toc.append(match.group("anchor"))
            else:
                errors.append(f"line {number}: malformed table of contents entry")
            continue
        match = ITEM_RE.match(line)
        if not match:
            errors.append(f"line {number}: item must be '- [Name](https://url) - Description.'")
            continue
        desc = match.group("desc")
        if not (desc[0].isupper() or desc[0] == "`"):
            errors.append(f"line {number}: description must start with a capital letter")
        if not desc.endswith("."):
            errors.append(f"line {number}: description must end with a period")
        current.items.append((match.group("name"), match.group("url")))
    return toc, sections, errors


def check(text: str) -> tuple[list[str], set[str]]:
    toc, sections, errors = parse(text)
    listed = [s for s in sections if s.title not in UNLISTED]
    expected = [github_anchor(s.title) for s in listed]
    if toc != expected:
        errors.append(f"table of contents {toc} does not match headings {expected}")
    urls: list[str] = []
    for section in listed:
        if not section.items:
            errors.append(f"section '{section.title}' is empty")
        names = [name.lower() for name, _ in section.items]
        if any(marker in section.title for marker in ALPHABETICAL_MARKERS) and names != sorted(
            names
        ):
            errors.append(f"section '{section.title}' must be alphabetical")
        urls.extend(url for _, url in section.items)
    seen: set[str] = set()
    for url in urls:
        if url in seen:
            errors.append(f"duplicate link {url}")
        seen.add(url)
    return errors, seen


def main(root: Path) -> int:
    results = {}
    failed = False
    for name in ("README.md", "README.vi.md"):
        errors, urls = check((root / name).read_text(encoding="utf-8"))
        results[name] = urls
        for error in errors:
            print(f"{name}: {error}")
        failed |= bool(errors)
    if results["README.md"] != results["README.vi.md"]:
        diff = results["README.md"] ^ results["README.vi.md"]
        print(f"README.md and README.vi.md list different links: {sorted(diff)}")
        failed = True
    print("list checks", "failed" if failed else "passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")))
