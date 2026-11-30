from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY = (
    "A lacy-edged fried egg on hot cinnamon-sugar toast is just French toast with "
    "self-respect, trading soggy bread for crackly spiced crust, flaky salt, and molten yolk custard."
)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
