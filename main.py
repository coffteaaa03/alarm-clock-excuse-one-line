"""Write the alarm-clock excuse entry, failing fast if it breaks the 200-char gate."""

import os

ENTRY = "I was set for 7:00, but you whispered 'not today' and buried me under two pillows, so I respected your wishes and let HR respect them too, in writing."


def main():
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
