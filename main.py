import os

TEXT = "I force-pushed Friday as a ritual: main enters the weekend clean, its history trimmed like nails. Sorry — the old commits knew what they did."


def main():
    out_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
