from pathlib import Path

LINE = "I am going to smash you into so many tiny digital pieces that not even Amazon Same-Day Delivery could save you."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the competition entry line to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
