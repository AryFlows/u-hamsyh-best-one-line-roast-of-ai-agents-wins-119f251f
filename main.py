"""Entry for make.fun bounty: Best One-Line Roast of AI Agents Wins.

Writes one single-sentence roast (110 characters, within the 1-160 gate)
to entry.txt in the output directory: $MAKEFUN_OUTPUT_DIR when set (local
testing), otherwise /output (the grader). The text is written with no
trailing newline so the character count is exact.
"""

import os

ENTRY = "My 'autonomous' agent needs my click every 30 seconds — less an employee, more a doorbell with a subscription."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
