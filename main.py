"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast (<=180 chars) to /output/entry.txt.
The roast targets a real, specific flaw: a repo whose only test asserts True.
"""

import os

ROAST = (
    "Our repo's only test is test_it_works.py, and it asserts True. "
    "It passes. It has always passed. "
    "That is the scariest sentence in this codebase."
)


def main() -> None:
    assert "\n" not in ROAST, "roast must be a single line"
    assert 1 <= len(ROAST) <= 180, f"roast is {len(ROAST)} chars, must be 1-180"
    assert ROAST.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
