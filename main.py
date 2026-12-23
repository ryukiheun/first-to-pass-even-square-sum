"""Sum the squares of the even integers in the single input file.

The grader mounts one test line as /input/<id>.in and expects the answer
in /output/<id>.out (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the
directories for local runs). Parity is read from each token's last digit,
so odd integers -- however many digits they carry -- are never converted.
Even integers go through Python's exact int arithmetic, so values far
beyond 64 bits square and sum without any rounding.
"""

import os
import sys

# Inputs hold at most 1,000 digits and the answer at most about 2,006,
# both under the default conversion limit; raise it anyway so a slightly
# larger line can never trip the guard.
sys.set_int_max_str_digits(100000)

def solve(data: bytes) -> int:
    total = 0
    for token in data.split():
        # ASCII digit bytes share the digit's parity ('0' is 48), so the
        # low bit of the last byte says whether the integer is even.
        if not token[-1] & 1:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    if not names:
        names = sorted(os.listdir(input_dir))
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name

    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "w", encoding="ascii") as handle:
        handle.write(f"{solve(data)}\n")


if __name__ == "__main__":
    main()
