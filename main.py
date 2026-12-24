from pathlib import Path

TEXT = "mom im in the driveway, you were right about him, can i come in"


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT.strip().lower() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
