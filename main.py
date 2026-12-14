"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the one-liner to /output/entry.txt when that directory is
available (the judge sandbox), otherwise falls back to a local
output/entry.txt next to this file.
"""

import os

LINE = (
    "You presented my idea at the all-hands with my typo still on slide 4 "
    "— congratulations, it's the first time my work got promoted before I did."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(f"Wrote {len(LINE)} chars to {out_path}")
    print(LINE)


if __name__ == "__main__":
    main()
