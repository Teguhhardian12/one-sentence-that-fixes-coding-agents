#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the broken verification loop: an agent declaring a fix
done without ever showing the failing test fail before the change and pass
after it.
"""

import os

SENTENCE = (
    "Never call a fix done until the failing test fails before your change "
    "and passes after it; if you cannot run the test, say so instead of "
    "claiming success."
)


def main() -> None:
    # A system-prompt line must be paste-ready: one line, no leading or
    # trailing whitespace, and inside the bounty's 1-200 character gate.
    if SENTENCE != SENTENCE.strip() or "\n" in SENTENCE:
        raise ValueError("sentence must be a single clean line")
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError(
            f"sentence must be 1-200 characters, got {len(SENTENCE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to /output/entry.txt")
    print(SENTENCE)


if __name__ == "__main__":
    main()
