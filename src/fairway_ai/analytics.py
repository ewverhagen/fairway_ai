"""
Analytics functions for Fairway AI.

These functions operate on domain models only.
They know nothing about HTML, HTTP or databases.
"""

from __future__ import annotations

from dataclasses import dataclass
from statistics import mean

from fairway_ai.models import Shot


@dataclass(slots=True)
class ClubStatistics:
    """Statistics for a single golf club."""

    club: str
    shots: int
    average_distance: float
    longest_distance: int
    shortest_distance: int
    good_shots: int
    bad_shots: int
    good_percentage: float


def club_statistics(shots: list[Shot]) -> list[ClubStatistics]:
    """
    Calculate statistics for every club used.

    Returns:
        A list of ClubStatistics sorted alphabetically by club.
    """

    clubs: dict[str, list[Shot]] = {}

    for shot in shots:
        clubs.setdefault(shot.club, []).append(shot)

    results: list[ClubStatistics] = []

    for club in sorted(clubs):

        club_shots = clubs[club]

        distances = [s.distance for s in club_shots]

        good = sum(1 for s in club_shots if s.good)
        bad = len(club_shots) - good

        results.append(
            ClubStatistics(
                club=club,
                shots=len(club_shots),
                average_distance=mean(distances),
                longest_distance=max(distances),
                shortest_distance=min(distances),
                good_shots=good,
                bad_shots=bad,
                good_percentage=100 * good / len(club_shots),
            )
        )

    return results