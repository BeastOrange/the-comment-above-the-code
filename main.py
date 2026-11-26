from pathlib import Path

ENTRY = "Yes, the sleep(500) is load-bearing. No, I don't know why. Yes, I tried removing it."


def main():
    if not ENTRY or not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise SystemExit(
            f"Error: ENTRY must be non-blank and between 1 and 200 characters long (got length {len(ENTRY)})."
        )

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
