"""Write the forgetting-to-reply excuse to /output/entry.txt.

The excuse escalates from a reply composed in my head to a brain that
filed it as sent, imaginary read receipts and all.
"""

import os

LINE = (
    "I typed the perfect reply in my head, nodded at it, felt the closure, "
    "and my brain filed it under 'sent' — complete with imaginary read receipts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
