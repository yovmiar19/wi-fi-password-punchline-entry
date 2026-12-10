# Wi-Fi Password Punchline Sprint — make.fun entry

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/yovmiar19/wi-fi-password-punchline-entry/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/yovmiar19/wi-fi-password-punchline-entry/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One-line comedy entry for the [Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078) on make.fun.

## Entry

> My will just says 'check under the router.'

43 characters, one line, about Wi-Fi passwords.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`/output/entry.txt` — exactly, UTF-8, with no trailing newline.

```bash
python3 main.py
```

## Verification

The entry is exactly 43 characters / 43 bytes, UTF-8, with no trailing
newline. `main.py` verifies this itself after writing: it reads
`/output/entry.txt` back and asserts the bytes match the entry line
exactly (and that the length is 43). You can check it independently:

```bash
python3 main.py
wc -c /output/entry.txt   # 43
cat /output/entry.txt      # My will just says 'check under the router.'
```
