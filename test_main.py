"""Differential tests for main.py: run with `python3 test_main.py`."""

import os
import pathlib
import random
import subprocess
import tempfile

REPO = pathlib.Path(__file__).resolve().parent


def run(data: bytes) -> bytes:
    with tempfile.TemporaryDirectory() as tmp:
        input_dir = pathlib.Path(tmp) / "in"
        output_dir = pathlib.Path(tmp) / "out"
        input_dir.mkdir()
        output_dir.mkdir()
        (input_dir / "case.in").write_bytes(data)
        env = {
            **os.environ,
            "MAKEFUN_INPUT_DIR": str(input_dir),
            "MAKEFUN_OUTPUT_DIR": str(output_dir),
        }
        subprocess.run(
            ["python3", "-P", "-s", str(REPO / "main.py")], check=True, env=env
        )
        return (output_dir / "case.out").read_bytes()


def expected(values) -> bytes:
    return str(sum(v * v for v in values if v % 2 == 0)).encode() + b"\n"


def main() -> None:
    # Public examples from the brief.
    assert run(b"1 2 3 4\n") == b"20\n"
    assert run(b"3 5 7\n") == b"0\n"
    assert run(b"-2 0 5 10\n") == b"104\n"

    # Edges: zero, negatives, huge values, machine-integer boundaries, repeats.
    edges = [
        [0],
        [-7, 0, 5],
        [-2],
        [10**1000 - 2],
        [-(10**1000 - 2)],
        [2**53 + 2, -(2**63), 2**127, 2**128],
        [6, 6, 6],
    ]
    for values in edges:
        assert run((" ".join(map(str, values)) + "\n").encode()) == expected(values)

    # Extra whitespace and a missing final newline are tolerated.
    assert run(b"  -2   0 5 10") == b"104\n"

    # Randomized differential check against brute force.
    random.seed(20261220)
    for _ in range(200):
        values = []
        for _ in range(random.randint(1, 60)):
            kind = random.random()
            if kind < 0.6:
                values.append(random.randint(-10**6, 10**6))
            elif kind < 0.85:
                values.append(random.randint(-10**30, 10**30))
            else:
                digits = random.randint(100, 1000)
                values.append(
                    random.randint(10 ** (digits - 1), 10**digits - 1)
                    * random.choice([-1, 1])
                )
        assert run((" ".join(map(str, values)) + "\n").encode()) == expected(values)

    print("all tests passed")


if __name__ == "__main__":
    main()
