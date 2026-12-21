"""Tests for Lesson 0001: cashier's algorithm for coin changing."""

from collections import Counter

import pytest

from greedy.coins import POSTAGE_COINS, US_COINS, cashiers_algorithm


def _assert_makes_amount(
    coins: list[int],
    amount: int,
    denominations: tuple[int, ...],
) -> None:
    allowed = set(denominations)
    assert all(coin in allowed for coin in coins)
    assert sum(coins) == amount


class TestCashiersAlgorithmUS:
    def test_zero_amount_returns_empty_list(self) -> None:
        assert cashiers_algorithm(0, US_COINS) == []

    def test_thirty_four_cents(self) -> None:
        coins = cashiers_algorithm(34, US_COINS)
        assert coins is not None
        _assert_makes_amount(coins, 34, US_COINS)
        assert coins == [25, 5, 1, 1, 1, 1]
        assert len(coins) == 6

    def test_two_dollars_eighty_nine(self) -> None:
        coins = cashiers_algorithm(289, US_COINS)
        assert coins is not None
        _assert_makes_amount(coins, 289, US_COINS)
        assert Counter(coins) == Counter({100: 2, 25: 3, 10: 1, 1: 4})
        assert len(coins) == 10

    def test_exact_denomination(self) -> None:
        assert cashiers_algorithm(25, US_COINS) == [25]
        assert cashiers_algorithm(100, US_COINS) == [100]

    def test_unsorted_denominations_are_accepted(self) -> None:
        coins = cashiers_algorithm(34, (25, 1, 100, 10, 5))
        assert coins == [25, 5, 1, 1, 1, 1]


class TestCashiersAlgorithmFailures:
    def test_postage_140_is_feasible_but_not_optimal(self) -> None:
        coins = cashiers_algorithm(140, POSTAGE_COINS)
        assert coins is not None
        _assert_makes_amount(coins, 140, POSTAGE_COINS)
        # Slide counterexample: greedy uses eight coins; 70 + 70 uses two.
        assert coins == [100, 34, 1, 1, 1, 1, 1, 1]
        assert len(coins) == 8

    def test_seven_eight_nine_cannot_make_fifteen(self) -> None:
        # Greedy takes 9, remainder 6, then reports no solution.
        # 7 + 8 is a feasible optimum the cashier never sees.
        assert cashiers_algorithm(15, (7, 8, 9)) is None

    def test_missing_unit_coin_can_still_succeed(self) -> None:
        coins = cashiers_algorithm(16, (7, 8, 9))
        assert coins is not None
        _assert_makes_amount(coins, 16, (7, 8, 9))
        assert coins == [9, 7]


class TestCashiersAlgorithmErrors:
    def test_negative_amount_raises_value_error(self) -> None:
        with pytest.raises(ValueError):
            cashiers_algorithm(-1, US_COINS)

    def test_non_positive_denomination_raises_value_error(self) -> None:
        with pytest.raises(ValueError):
            cashiers_algorithm(10, (1, 5, 0))
        with pytest.raises(ValueError):
            cashiers_algorithm(10, (1, -5, 10))
