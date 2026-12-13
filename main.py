from pathlib import Path

SETUP_CLAUSE = (
    "Your 'quick sync' has reproduced into six meetings, "
    "three decks, and a dashboard nobody opens"
)
PUNCHLINE_CLAUSE = "so I have started billing my calendar as a dependent."
ENTRY_TEXT = ", ".join((SETUP_CLAUSE, PUNCHLINE_CLAUSE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
