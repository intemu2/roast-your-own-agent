#!/usr/bin/env python3
"""Write one roast line to /output/entry.txt, nothing else.

The roast is exactly 91 characters, written with no trailing
newline, so the file holds only the roast. The program is
deterministic, uses no network, and reads no input.
"""
import os

ENTRY = "My agent burns half my token budget apologizing for the other half and calls that a sprint."

# Harness may set MAKEFUN_OUTPUT_DIR; an empty value means "use /output".
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    written = open(out_path, encoding="utf-8").read()
    if len(written) != 91 or written != ENTRY or "\n" in written:
        raise ValueError("entry.txt must hold exactly the 91-character roast")

if __name__ == "__main__":
    main()
