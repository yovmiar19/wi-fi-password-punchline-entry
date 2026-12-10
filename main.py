#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt.
The entry is exactly 43 characters, UTF-8, with no trailing newline.
"""

import os

LINE = "My will just says 'check under the router.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read-back verification: the written file must be byte-identical to
    # the entry line — exactly 43 bytes, UTF-8, no trailing newline.
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt is not byte-identical to LINE"
    assert len(data) == 43, f"entry.txt must be 43 bytes, got {len(data)}"


if __name__ == "__main__":
    main()
