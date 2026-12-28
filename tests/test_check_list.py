from pathlib import Path

from tools.check_list import check, github_anchor, main

ROOT = Path(__file__).parent.parent

GOOD = """# T

## Contents

- [Tools](#tools)

## Tools

- [A](https://a.example) - First thing.
- [B](https://b.example) - `b` thing.

## Contributing

x
"""


def test_repository_lists_pass() -> None:
    assert main(ROOT) == 0


def test_anchor() -> None:
    assert github_anchor("AI and MCP") == "ai-and-mcp"
    assert github_anchor("Chính thức (Official)") == "chính-thức-official"
    assert github_anchor("Vietnamese-specific tools") == "vietnamese-specific-tools"


def test_good_list() -> None:
    errors, urls = check(GOOD)
    assert errors == []
    assert urls == {"https://a.example", "https://b.example"}


def test_detects_problems() -> None:
    bad = (
        GOOD.replace("First thing.", "first thing")
        .replace("- [B](https://b.example)", "- [0](https://a.example)")
        .replace("(#tools)", "(#tool)")
    )
    errors = "\n".join(check(bad)[0])
    assert "capital letter" in errors
    assert "end with a period" in errors
    assert "duplicate link" in errors
    assert "alphabetical" in errors
    assert "table of contents" in errors
    assert "item must be" in "\n".join(check(GOOD + "\n## Extra\n\n- broken\n")[0])
