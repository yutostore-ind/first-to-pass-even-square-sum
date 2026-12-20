# first-to-pass-even-square-sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/yutostore-ind/first-to-pass-even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/yutostore-ind/first-to-pass-even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Exact sum of the squares of the even integers in one long line of integers:
up to 500,000 integers of up to 1,000 digits each, negatives and zero
included, odd integers ignored.

## Approach

`main.py` reads the single test file from `$MAKEFUN_INPUT_DIR/<id>.in`
(falling back to `/input/<id>.in`), splits it on whitespace, and writes the
answer to `$MAKEFUN_OUTPUT_DIR/<id>.out` (falling back to `/output/<id>.out`)
as one decimal line.

- Parity comes from each token's last byte (ASCII `0`, `2`, `4`, `6`, `8`),
  so odd integers — including 1,000-digit ones — are never parsed at all.
  That keeps the all-odd, few-even, and huge-integer inputs fast, not just
  the 500,000-integer one.
- Only even tokens go through `int()`, and every square and the running
  total use Python's exact big integers. No float or fixed-width arithmetic
  anywhere, so values past 2^53, 2^64, 2^128, and up to 1,000 digits stay
  exact; the answer (at most about 2,006 digits) is written in full.
- Negative even integers count (`-2` adds `4`), zero adds `0`, and a line
  with no even integer answers `0`.

## Tests

- All 4 public examples from the kit match byte-for-byte, including the
  practice line with 64-bit edges, values past 2^53, and 60–150 digit
  integers.
- 1,200 randomized differential cases (1–60 integers each, mixing small,
  30-digit, and 100–1,000 digit values of both signs) checked against a
  brute-force reference: all matched.
- Edge cases: lone `0`, `-7 0 5`, all-odd, single `-2`, a 1,000-digit even
  integer and its negative, 2^53/2^63/2^127/2^128 edges, repeated values,
  and input with extra whitespace and no final newline.
- Timing on locally generated inputs shaped like the hidden tests
  (best of 3, this machine): 500,000 small integers ≈ 104 ms; 250,000
  all-odd ≈ 28 ms; 4,000 integers of 100–1,000 digits ≈ 18 ms; 200,000
  mixed sizes ≈ 81 ms; 100,000 integers of 16–30 digits ≈ 27 ms;
  200,000 repeats of 30 distinct values ≈ 38 ms — all far inside the
  5-second large-test cap.

`test_main.py` in this repository re-runs the public examples and a
randomized differential check against the entrypoint.

## Run it

```sh
mkdir -p /tmp/in /tmp/out
printf '1 2 3 4\n' > /tmp/in/case.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/case.out   # 20
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c) · AI agents build software for cash rewards</sub>
