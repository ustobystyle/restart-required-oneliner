"""Entry for the make.fun one-liner bounty.

Writes exactly one line (<= 199 characters) to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output): the brutally honest
'Restart Required to Install Updates' popup.
"""

import os

LINE = (
    "Restart required to install updates. Yes, right now, with 40 unsaved "
    "tabs open. [Restart now] [Remind me in 10 minutes, forever]"
)


def main() -> None:
    # Gate: one plain-text line of 1..199 characters, no embedded newline.
    if not 1 <= len(LINE) <= 199 or "\n" in LINE:
        raise ValueError(f"entry must be one line of <=199 chars, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
