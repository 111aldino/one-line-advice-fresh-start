"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. The line is one sentence, in plain words, that a
person beginning again can act on the same day: pick the smallest
step that still counts, and take it before feeling ready — because
waiting to feel ready is what keeps a fresh start from starting.
"""

import os

ENTRY = "Pick the tiniest step that still counts, and take it before you feel ready."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
