from pathlib import Path

LINE = "I opened the fridge at midnight for water and left negotiating with leftover cake like it had called the meeting."

def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
