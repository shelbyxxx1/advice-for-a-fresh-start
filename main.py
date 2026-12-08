"""Write one gentle, practical sentence for someone starting over."""

import os
from pathlib import Path


MAX_CHARS = 120
LINE = "Clear one chair today; you can begin again with a place to rest, not another thing to prove."


def write_entry(output_dir: Path) -> None:
    text = LINE + "\n"
    assert 1 <= len(text) <= MAX_CHARS and text.strip()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
