from pathlib import Path

# One excuse, delivered exactly as written.

LINE = "Sorry I'm late — my toddler put my work shoes in the washing machine and pressed start, hence the gardening boots."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
