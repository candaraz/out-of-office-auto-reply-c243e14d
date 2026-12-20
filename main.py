"""Write the one-line out-of-office auto-reply entry."""

import os

LINE = (
    "I'm out of office recovering from a three-hour meeting "
    "that could have been this auto-reply."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # Local fallback only; the harness provides a writable /output.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
