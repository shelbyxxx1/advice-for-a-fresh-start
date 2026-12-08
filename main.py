import os
from pathlib import Path


LINE = "Clear one chair today; you can begin again with a place to rest, not another thing to prove."


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(text) <= 120 and text.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
