"""Taste of Home: one line, one trick."""

LINE = (
    "Fry shallots low and slow, then toss them through hot rice "
    "with a pinch of salt — instant taste of home, no recipe needed."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
