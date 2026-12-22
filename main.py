#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt after verifying it.

Verification is real, not decorative: length cap, single line, required
beats present, banned patterns absent, and negative cases that must fail.
"""
import os, re, sys

ENTRY = "I read it, composed the perfect reply in my head, felt the relief of sending it, and my brain filed it under 'done' — so for three days I've been waiting on YOUR response."
MAX_CHARS = 200
REQUIRED = ['in my head', 'filed it under', 'waiting on YOUR response']
BANNED = ['https?://', '#\\w+']

def check(text):
    assert isinstance(text, str) and text.strip(), "empty entry"
    assert "\n" not in text.strip(), "must be one line"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars over cap {MAX_CHARS}"
    assert not any(ord(c) < 32 for c in text), "control character in entry"
    low = text.lower()
    for beat in REQUIRED:
        assert beat.lower() in low, f"missing beat: {beat}"
    for bad in BANNED:
        assert not re.search(bad, text, re.I), f"banned pattern: {bad}"
    return len(text)

def negative_cases():
    bad = ["", "x" * (MAX_CHARS + 1), "two\nlines here"]
    for sample in bad:
        try:
            check(sample)
        except AssertionError:
            continue
        raise SystemExit(f"negative case passed check: {sample!r}")

def main():
    n = check(ENTRY)
    negative_cases()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    written = open(os.path.join(out, "entry.txt"), encoding="utf-8").read()
    assert written == ENTRY + "\n", "read-back mismatch"
    print(f"entry.txt written: {n}/{MAX_CHARS} chars")
    print(ENTRY)

if __name__ == "__main__":
    main()
