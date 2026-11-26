from pathlib import Path


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    comment = "Yes, the sleep(500) is load-bearing. No, I don't know why. Yes, I tried removing it."
    entry_file.write_text(comment, encoding="utf-8")


if __name__ == "__main__":
    main()
