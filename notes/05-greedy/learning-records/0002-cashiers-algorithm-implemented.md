# Cashier’s Algorithm Implemented

The learner implemented cashier’s algorithm in `src/greedy/coins.py`. The function accepts unsorted denominations, returns the greedy coin list, returns `[]` for amount 0, returns `None` when no remaining coin fits, and raises `ValueError` on a negative amount or a non-positive denomination.

## Evidence
- `uv run pytest tests/greedy/test_coins.py` — 10 passed on 21 Dec 2026, including U.S. 34 and 289, postage 140, `{7, 8, 9}` for 15, and unsorted U.S. coins.
- `uv run ruff check src/greedy tests/greedy` clean.

## Implications
- Ready for Lesson 0002: interval scheduling by earliest finish time, with the stays-ahead proof and the three failing-order counterexamples.
- The U.S. replacement-table proof was not recited in chat. Ask for that write-up if a later coin or canonical-system question shows the table is still shaky.
