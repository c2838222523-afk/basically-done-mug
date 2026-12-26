"""Basically Done — v2 final.

Revision reason: v1 was a generic polite plea anyone could send. Per the
lessons from past anthropomorphic-text contests, the winning formula is
blackmail: a secret the object overheard + a hard deadline + a short
reversal. The mug sat on the desk all morning, so it heard the human tell
Priya the deadline was "basically done" — now it trades silence for a
refill by 3:10, and the punchline turns on what "basically" means.
145 characters, one line, clean office comedy.
Writes the single text message to /output/entry.txt.
"""
import os

ENTRY = (
    "3 PM, empty since noon. I heard you tell Priya the deadline was "
    "'basically done.' Refill me by 3:10 or I tell her what basically "
    "means. —Your mug"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
