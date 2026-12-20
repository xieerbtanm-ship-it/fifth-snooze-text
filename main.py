#!/usr/bin/env python3
"""Write the fifth-snooze alarm clock one-liner to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Snooze five. Your 9am is in twelve minutes. The floor is cold, "
    "the blanket is warm, and last night you promised me a new morning."
)
PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 139:
        raise ValueError(f"entry must be 1-139 characters, got {len(text)}")


def write_entry(text: str) -> Path:
    validate(text)
    for target in (PRIMARY_OUTPUT, FALLBACK_OUTPUT):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            if target is FALLBACK_OUTPUT:
                raise
            continue
    raise RuntimeError("no writable output path")


def main() -> None:
    written = write_entry(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {written}")


if __name__ == "__main__":
    main()
