"""Cashier's algorithm for coin changing.

Lesson 0001 exercise: greedy coin changing. The cashier's rule is optimal
for U.S. denominations {1, 5, 10, 25, 100} and can fail on other systems.
"""

from __future__ import annotations

from collections.abc import Sequence

US_COINS: tuple[int, ...] = (1, 5, 10, 25, 100)
POSTAGE_COINS: tuple[int, ...] = (1, 10, 21, 34, 70, 100, 350, 1225, 1500)


def cashiers_algorithm(
    amount: int,
    denominations: Sequence[int],
) -> list[int] | None:
    """Make `amount` with the fewest coins the cashier's rule will take.

    At each step, take one coin of the largest denomination that does not
    exceed the remaining amount. Repeat until the remainder is 0.

    Return the chosen coin values in the order they were taken (largest
    first). Repeated values are allowed: 34 with `US_COINS` is
    `[25, 5, 1, 1, 1, 1]`. The slide pseudocode writes a set; coins can
    repeat, so this lab returns a list.

    Return `[]` when `amount` is 0. Return `None` when no denomination is
    at most the remaining amount (the slide's "no solution" case). That
    can happen even when some other combination of the same coins would
    make the amount.

    Do not assume `denominations` is sorted, and do not assume 1 is
    present.

    Raises:
        ValueError: If `amount` is negative, or if any denomination is
            not a positive integer.
    """
    if amount < 0 or any(n <= 0 for n in denominations):
        raise ValueError("amount or denominators cannot be negative")

    result = []
    remaining = amount
    while remaining > 0:
        target = max((n for n in denominations if n <= remaining), default=None)
        if target is None:
            return None
        result.append(target)
        remaining -= target

    return result
