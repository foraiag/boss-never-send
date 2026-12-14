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


def validate(line: str) -> str:
    """Return `line` unchanged, or raise ValueError if it breaks the brief.

    The bounty wants exactly one sendable line: 1-200 characters, a
    single line (no embedded newlines), and no leading/trailing space
    that would look sloppy in the output file.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no newlines")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    return line


def output_path() -> str:
    """Pick where entry.txt goes.

    The judge sandbox mounts /output, so write there when it exists.
    Locally (no /output), fall back to an output/ folder next to this
    file, creating it if needed, so a plain `python3 main.py` works
    anywhere without touching the filesystem root.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    line = validate(LINE)
    out_path = output_path()

    try:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError as exc:
        raise SystemExit(f"could not write entry to {out_path}: {exc}") from exc

    print(f"Wrote {len(line)} chars to {out_path}")
    print(line)


if __name__ == "__main__":
    main()
