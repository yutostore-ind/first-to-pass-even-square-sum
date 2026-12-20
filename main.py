"""First-to-Pass Even-Square Sum.

Reads the single test line from $MAKEFUN_INPUT_DIR/<id>.in (falling back to
/input/<id>.in) and writes the sum of the squares of the even integers to
$MAKEFUN_OUTPUT_DIR/<id>.out (falling back to /output/<id>.out).

Integers may have up to 1,000 digits, so all arithmetic uses Python's exact
integers; no float or fixed-width arithmetic is involved anywhere.

Parity is read from each token's last byte (the ASCII codes of 0, 2, 4, 6, 8),
so odd integers -- including 1,000-digit ones -- are never parsed at all.
Only even tokens go through int(), which keeps the all-odd, few-even and
huge-integer shapes fast as well as the 500,000-integer shape.
"""

import os


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    name = next(entry for entry in os.listdir(input_dir) if entry.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    even_last_byte = {48, 50, 52, 54, 56}  # ASCII "0", "2", "4", "6", "8"
    total = 0
    for token in data.split():
        if token[-1] in even_last_byte:
            value = int(token)
            total += value * value

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[: -len(".in")] + ".out"), "w") as handle:
        handle.write(f"{total}\n")


if __name__ == "__main__":
    main()
