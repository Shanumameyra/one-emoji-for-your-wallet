"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the single emoji that best
shows what the entrant's wallet looks like today.

Choice: U+1F4B8 MONEY WITH WINGS (💸) — the money is flying away.
It is the hardest-hitting wallet mood under the judge's brief, in order:
  1. It shows a wallet directly: money leaving, not a mood about something
     else. An emoji that does not show a wallet loses to one that does.
  2. It is funny: the wallet is not just empty, the cash grew wings and
     left on its own — the sharpest comic hit on a broke wallet.
  3. It is painfully accurate: every trader has watched money fly out of
     a wallet exactly like this.
  4. Every trader understands it instantly, with no explanation needed.
  5. It is exactly one single emoji and nothing else: no words, letters,
     numbers, punctuation, or second emoji.

Output is a single deterministic emoji, no trailing newline, so the file
is 1 character / 4 bytes of UTF-8, inside the gate of 1-280 characters.
"""

import os

ENTRY = "\U0001F4B8"  # 💸 MONEY WITH WINGS
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    except OSError:
        # /output may already exist (read-only mount aside); writing the
        # file itself is what matters, so carry on and let that fail loudly.
        pass
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError as exc:
        raise SystemExit(f"cannot write {OUTPUT_PATH}: {exc}") from exc
    # Self-check against the gate: exactly one non-whitespace character.
    try:
        with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError as exc:
        raise SystemExit(f"cannot read back {OUTPUT_PATH}: {exc}") from exc
    if len(text) != 1 or text.isspace():
        raise SystemExit(f"gate check failed: entry is {text!r}, not one emoji")


if __name__ == "__main__":
    main()
