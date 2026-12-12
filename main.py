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
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
