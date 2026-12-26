"""Basically Done — v1 draft.

First pass: a generic polite plea from an empty mug at 3 PM.
Writes the single text message to /output/entry.txt.
"""
import os

ENTRY = "Hi, it's your mug. I've been empty since noon and it's 3 PM now. Could you please refill me with coffee? I would really appreciate it. Thank you!"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
