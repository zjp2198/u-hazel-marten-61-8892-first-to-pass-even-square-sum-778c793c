#!/usr/bin/env python3
"""Sum of squares of the even integers in one line of space-separated ints.

Grader layout: the test line is the only file in /input (<id>.in) and the
answer goes to /output/<id>.out. Falls back to stdin/stdout when /input
holds no file, so the program also matches the plain brief.
"""
import os
import sys


def solve(data: bytes) -> int:
    total = 0
    # Odd tokens are skipped by their last digit, so huge odd integers
    # (up to 1000 digits) are never parsed.
    for tok in data.split():
        if tok[-1:] in b"02468":
            n = int(tok)
            total += n * n
    return total


def main() -> None:
    names = []
    if os.path.isdir("/input"):
        names = [n for n in os.listdir("/input")
                 if os.path.isfile(os.path.join("/input", n))]
    if names:
        name = sorted(names)[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", out_name), "w") as f:
            f.write(str(solve(data)) + "\n")
    else:
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")


if __name__ == "__main__":
    main()
