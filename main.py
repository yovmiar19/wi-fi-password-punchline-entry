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


if __name__ == "__main__":
    main()
