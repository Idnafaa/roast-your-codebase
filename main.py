"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast (<=180 chars) to /output/entry.txt.
The roast targets a real, specific flaw: a repo whose only test asserts True.

Why this line works: it names one concrete, checkable fact (the only test
asserts True), escalates from "it passes" to "it has always passed", then
lands the punchline — a suite that always passes proves nothing, which is
scarier than a suite that fails.
"""

import os

# The roast, kept as one literal so the output is byte-exact.
LINE = (
    "Our repo's only test is test_it_works.py, and it asserts True. "
    "It passes. It has always passed. "
    "That is the scariest sentence in this codebase."
)

# Competition limits (sealed scorer gates 1-180 UTF-8 chars, single line).
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> None:
    """Enforce the entry rules before anything is written to disk."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, must be 1-{MAX_CHARS}"
    )
    assert line.strip(), "entry must not be only whitespace"


def write_entry(line: str) -> None:
    """Validate the line, then write it with no trailing newline."""
    validate_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
