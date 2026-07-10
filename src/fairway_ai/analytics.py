"""
Analytics engine for Fairway AI.
"""

from __future__ import annotations

from dataclasses import dataclass
from statistics import mean, median

from fairway_ai.models import Shot
from fairway_ai.repository import Repository


@dataclass
class ClubStatistics:
    club: str
    shots: int
    average_distance: float
    median_distance: float
    longest_distance: int
    shortest_distance: int
    good_shots: int
    good_percentage: float


@dataclass
class CareerSummary:
    rounds: int
    total_shots: int
    average_score: float
    best_score: int
    worst_score: int


class CareerAnalytics:
    """
    High-level analytics built on top of the Repository.
    """

    def __init__(self, repository: Repository):
        self.repo = repository

    # ---------------------------------------------------------
    # Career
    # ---------------------------------------------------------

    def career_summary(self) -> CareerSummary:

        rounds = self.repo.get_rounds()

        scores = [r.score for r in rounds]

        return CareerSummary(
            rounds=len(rounds),
            total_shots=self.repo.shot_count(),
            average_score=mean(scores),
            best_score=min(scores),
            worst_score=max(scores),
        )

    # ---------------------------------------------------------
    # Clubs
    # ---------------------------------------------------------

    def club_statistics(self, club: str) -> ClubStatistics:

        shots = self.repo.get_shots(club=club)

        if not shots:
            raise ValueError(f"No shots found for '{club}'.")

        distances = [s.distance for s in shots]
        good_shots = [s for s in shots if s.good]

        return ClubStatistics(
            club=club,
            shots=len(shots),
            average_distance=mean(distances),
            median_distance=median(distances),
            longest_distance=max(distances),
            shortest_distance=min(distances),
            good_shots=len(good_shots),
            good_percentage=100 * len(good_shots) / len(shots),
        )

    # ---------------------------------------------------------
    # Helpers
    # ---------------------------------------------------------

    def average_distance(self, club: str) -> float:

        shots = self.repo.get_shots(club=club)

        return mean(s.distance for s in shots)

    def median_distance(self, club: str) -> float:

        shots = self.repo.get_shots(club=club)

        return median(s.distance for s in shots)

    def good_percentage(self, club: str) -> float:

        shots = self.repo.get_shots(club=club)

        if not shots:
            return 0.0

        return (
            len([s for s in shots if s.good])
            / len(shots)
            * 100
        )

    def longest_shots(
        self,
        club: str | None = None,
        count: int = 10,
    ) -> list[Shot]:

        shots = self.repo.get_shots(club=club)

        return sorted(
            shots,
            key=lambda s: s.distance,
            reverse=True,
        )[:count]

    def clubs(self) -> list[str]:

        shots = self.repo.get_all_shots()

        return sorted({shot.club for shot in shots})