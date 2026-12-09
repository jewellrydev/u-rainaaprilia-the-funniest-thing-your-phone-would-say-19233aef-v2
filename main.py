"""The Funniest Thing Your Phone Would Say -- make.fun entry.

Writes one line to /output/entry.txt: the funniest thing a phone
would say if it could talk, in the phone's own voice.
"""

ENTRY = "I saved your 2:47 a.m. voice note to your ex as 'DO NOT SEND,' then autocorrect renamed it 'Wedding Vows' and emailed it to your dad."

assert 1 <= len(ENTRY) <= 200, f"ENTRY must be 1-200 chars, got {len(ENTRY)}"
assert "\n" not in ENTRY, "ENTRY must be a single line"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
