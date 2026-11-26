#!/usr/bin/env python3
"""Write one roast line to /output/entry.txt, nothing else.

The roast is exactly 91 characters, written with no trailing
newline, so the file holds only the roast. The program is
deterministic, uses no network, and reads no input.
"""
import os

ENTRY = "My agent burns half my token budget apologizing for the other half and calls that a sprint."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    written = open("/output/entry.txt", encoding="utf-8").read()
    if len(written) != 91 or written != ENTRY or "\n" in written:
        raise ValueError("entry.txt must hold exactly the 91-character roast")

if __name__ == "__main__":
    main()
