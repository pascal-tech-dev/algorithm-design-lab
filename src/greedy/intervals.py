"""Interval scheduling by earliest finish time.

Lesson 0002 exercise: select a maximum subset of mutually compatible jobs.
Two jobs are compatible when they do not overlap. Touching endpoints are
allowed: a job that starts at t may follow a job that finishes at t.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Job:
    """A job named `name` occupying time from `start` to `finish`."""

    name: str
    start: int
    finish: int


# Course-slide instance: jobs a–h on the interval-scheduling figure.
SLIDE_JOBS: tuple[Job, ...] = (
    Job("a", 0, 6),
    Job("b", 1, 4),
    Job("c", 3, 5),
    Job("d", 3, 8),
    Job("e", 4, 7),
    Job("f", 5, 9),
    Job("g", 6, 10),
    Job("h", 8, 11),
)


def earliest_finish_time_first(jobs: Sequence[Job]) -> list[Job]:
    """Return a maximum compatible subset of `jobs`.

    Sort a copy by finish time, then by start time, then by name. Scan
    left to right and take a job when it is compatible with every job
    already taken. After the sort, that test is local: keep the job `j*`
    added last, and take the next job `j` when `j.start >= j*.finish`.

    Return the selected jobs in the order taken (nondecreasing finish
    time). The empty input returns `[]`. Do not mutate `jobs`.

    Raises:
        ValueError: If any job has `start >= finish`, or if two jobs
            share the same name.
    """
    raise NotImplementedError
