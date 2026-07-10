"""
Club statistics.

Builds statistical profiles for golf clubs.
"""

from __future__ import annotations

from dataclasses import dataclass
from statistics import mean
from statistics import quantiles
from statistics import stdev

from fairway_ai.reference import ReferenceAnalyzer
from fairway_ai.repository import Repository
from fairway_ai.vector import (
    NormalizedShot,
    ShotVector,
)


@dataclass(slots=True)
class ClubStats:
    """
    Statistical profile of a golf club.
    """

    club: str

    shots: int

    average_forward: float
    average_lateral: float

    std_forward: float
    std_lateral: float

    p01_forward: float
    p05_forward: float
    p50_forward: float
    p95_forward: float
    p99_forward: float

    p01_lateral: float
    p05_lateral: float
    p50_lateral: float
    p95_lateral: float
    p99_lateral: float


class ClubAnalyzer:
    """
    Calculates club statistics from normalized shots.
    """

    def __init__(
        self,
        repository: Repository,
    ):
        self._repository = repository
        self._reference = ReferenceAnalyzer(
            repository
        )

    def analyze(
        self,
        club: str,
        good: bool = True,
    ) -> ClubStats:

        normalized: list[NormalizedShot] = []

        shots = self._repository.get_shots_with_rounds()

        for shot in shots:

            if shot.club != club:
                continue

            if good and not shot.good:
                continue

            try:
                reference = self._reference.bearing(
                    shot.course,
                    shot.hole,
                )

            except ValueError:
                #
                # No reference for this hole.
                #
                continue

            vector = ShotVector.from_shot_with_round(
                shot
            )

            normalized_shot = (
                NormalizedShot.from_vector(
                    vector=vector,
                    course=shot.course,
                    reference_bearing=reference,
                )
            )

            if normalized_shot is None:
                #
                # Recovery shot or GPS anomaly.
                #
                continue

            normalized.append(
                normalized_shot
            )

        if not normalized:
            raise ValueError(
                f"No normalized shots found for {club}"
            )

        forward = [
            shot.forward
            for shot in normalized
        ]

        lateral = [
            shot.lateral
            for shot in normalized
        ]

        #
        # Percentiles.
        #
        # statistics.quantiles(..., n=100)
        #
        # 0  = 1%
        # 4  = 5%
        # 49 = 50%
        # 94 = 95%
        # 98 = 99%
        #

        q_forward = quantiles(
            forward,
            n=100,
        )

        q_lateral = quantiles(
            lateral,
            n=100,
        )

        return ClubStats(
            club=club,

            shots=len(normalized),

            average_forward=mean(
                forward
            ),

            average_lateral=mean(
                lateral
            ),

            std_forward=stdev(
                forward
            ),

            std_lateral=stdev(
                lateral
            ),

            p01_forward=q_forward[0],
            p05_forward=q_forward[4],
            p50_forward=q_forward[49],
            p95_forward=q_forward[94],
            p99_forward=q_forward[98],

            p01_lateral=q_lateral[0],
            p05_lateral=q_lateral[4],
            p50_lateral=q_lateral[49],
            p95_lateral=q_lateral[94],
            p99_lateral=q_lateral[98],
        )