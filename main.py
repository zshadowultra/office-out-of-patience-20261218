"""Entry: Out of Office, Out of Patience — one line, at most 140 characters."""

import os

ENTRY = "I quit. Everything you called 'the system' was me at 3 a.m. Dave asked for more visibility in March — congratulations, Dave."


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
