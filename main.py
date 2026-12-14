import os
from pathlib import Path

TEXT = "I force-pushed Friday as a ritual: main enters the weekend clean, its history trimmed like nails. Sorry — the old commits knew what they did."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
