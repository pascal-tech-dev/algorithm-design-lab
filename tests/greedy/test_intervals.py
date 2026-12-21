"""Tests for Lesson 0002: interval scheduling by earliest finish time."""

import pytest

from greedy.intervals import SLIDE_JOBS, Job, earliest_finish_time_first


def _names(jobs: list[Job]) -> list[str]:
    return [job.name for job in jobs]


def _assert_compatible(jobs: list[Job]) -> None:
    ordered = sorted(jobs, key=lambda job: (job.start, job.finish, job.name))
    for left, right in zip(ordered, ordered[1:], strict=False):
        assert left.finish <= right.start


def _assert_subset(selected: list[Job], jobs: tuple[Job, ...] | list[Job]) -> None:
    catalog = {(job.name, job.start, job.finish) for job in jobs}
    for job in selected:
        assert (job.name, job.start, job.finish) in catalog
    assert len({job.name for job in selected}) == len(selected)


# Earliest start time takes the long job and then nothing else.
EARLIEST_START_COUNTEREXAMPLE: tuple[Job, ...] = (
    Job("long", 0, 10),
    Job("a", 1, 2),
    Job("b", 3, 4),
    Job("c", 5, 6),
    Job("d", 7, 8),
)

# Shortest interval takes the middle job and blocks both longer jobs.
SHORTEST_INTERVAL_COUNTEREXAMPLE: tuple[Job, ...] = (
    Job("left", 0, 4),
    Job("mid", 3, 5),
    Job("right", 4, 8),
)

# Slide counterexample for fewest conflicts: X overlaps only T2 and T3
# (two conflicts). The stacks raise every other job above two. Taking X
# first leaves T1 and T4. The top row T1–T4 is an optimum of size 4.
FEWEST_CONFLICTS_COUNTEREXAMPLE: tuple[Job, ...] = (
    Job("T1", 0, 3),
    Job("T2", 4, 7),
    Job("T3", 8, 11),
    Job("T4", 12, 15),
    Job("L", 2, 5),
    Job("X", 6, 9),
    Job("R", 10, 13),
    Job("S1", 2, 5),
    Job("S2", 2, 5),
    Job("S3", 2, 5),
    Job("U1", 10, 13),
    Job("U2", 10, 13),
    Job("U3", 10, 13),
)


class TestEarliestFinishTimeFirst:
    def test_empty_input_returns_empty_list(self) -> None:
        assert earliest_finish_time_first([]) == []

    def test_single_job_is_selected(self) -> None:
        job = Job("solo", 2, 5)
        assert earliest_finish_time_first([job]) == [job]

    def test_slide_instance_selects_b_e_h(self) -> None:
        selected = earliest_finish_time_first(SLIDE_JOBS)
        _assert_subset(selected, SLIDE_JOBS)
        _assert_compatible(selected)
        assert _names(selected) == ["b", "e", "h"]

    def test_touching_endpoints_are_compatible(self) -> None:
        jobs = (Job("first", 0, 3), Job("second", 3, 5))
        selected = earliest_finish_time_first(jobs)
        assert _names(selected) == ["first", "second"]

    def test_all_pairwise_compatible_jobs_are_kept_in_finish_order(self) -> None:
        jobs = (Job("c", 8, 9), Job("a", 0, 2), Job("b", 3, 5))
        selected = earliest_finish_time_first(jobs)
        assert _names(selected) == ["a", "b", "c"]

    def test_identical_overlaps_keep_one_job(self) -> None:
        jobs = (Job("late", 1, 4), Job("early", 1, 4))
        selected = earliest_finish_time_first(jobs)
        _assert_compatible(selected)
        assert len(selected) == 1
        # Same start and finish: name breaks the tie, so "early" is scanned first.
        assert selected[0].name == "early"

    def test_input_order_does_not_matter(self) -> None:
        shuffled = tuple(reversed(SLIDE_JOBS))
        selected = earliest_finish_time_first(shuffled)
        assert _names(selected) == ["b", "e", "h"]

    def test_does_not_mutate_the_input_sequence(self) -> None:
        jobs = list(SLIDE_JOBS)
        snapshot = list(jobs)
        earliest_finish_time_first(jobs)
        assert jobs == snapshot


class TestFailedGreedyRules:
    def test_earliest_start_counterexample_keeps_four_short_jobs(self) -> None:
        selected = earliest_finish_time_first(EARLIEST_START_COUNTEREXAMPLE)
        _assert_subset(selected, EARLIEST_START_COUNTEREXAMPLE)
        _assert_compatible(selected)
        assert _names(selected) == ["a", "b", "c", "d"]

    def test_shortest_interval_counterexample_keeps_both_long_jobs(self) -> None:
        selected = earliest_finish_time_first(SHORTEST_INTERVAL_COUNTEREXAMPLE)
        _assert_subset(selected, SHORTEST_INTERVAL_COUNTEREXAMPLE)
        _assert_compatible(selected)
        assert _names(selected) == ["left", "right"]

    def test_fewest_conflicts_counterexample_keeps_the_four_top_jobs(self) -> None:
        selected = earliest_finish_time_first(FEWEST_CONFLICTS_COUNTEREXAMPLE)
        _assert_subset(selected, FEWEST_CONFLICTS_COUNTEREXAMPLE)
        _assert_compatible(selected)
        assert _names(selected) == ["T1", "T2", "T3", "T4"]


class TestIntervalSchedulingErrors:
    def test_non_positive_length_raises_value_error(self) -> None:
        with pytest.raises(ValueError):
            earliest_finish_time_first([Job("bad", 4, 4)])
        with pytest.raises(ValueError):
            earliest_finish_time_first([Job("backwards", 5, 2)])

    def test_duplicate_names_raise_value_error(self) -> None:
        with pytest.raises(ValueError):
            earliest_finish_time_first([Job("a", 0, 1), Job("a", 2, 3)])
