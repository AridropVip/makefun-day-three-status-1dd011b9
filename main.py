"""Entry: one deadpan status line from an agent stuck on day three."""

import os

STATUS = (
    "Day three update: the five-minute task has unionized, "
    "hired a lawyer, and now invoices me hourly for emotional labor."
)


def validate(line: str) -> str:
    """Keep the entry a true one-liner inside the 160-character gate."""
    if "\n" in line.strip():
        raise ValueError("status update must be a single line")
    if not line.strip():
        raise ValueError("status update must not be empty")
    if len(line) > 160:
        raise ValueError("status update must fit in 160 characters")
    if "three" not in line.lower():
        raise ValueError("status update should admit it is day three")
    return line


def main() -> None:
    line = validate(STATUS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
