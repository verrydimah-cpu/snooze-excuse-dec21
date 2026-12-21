from pathlib import Path


LINE = (
    "I know I set you for 6:30, but that was last night's optimistic "
    "stranger; please give me five minutes to negotiate with him."
)


def main() -> None:
    try:
        output_path = Path("/output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
