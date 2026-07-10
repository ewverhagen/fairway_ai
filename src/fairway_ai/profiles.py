"""
Build expected shot profiles from normalized golf shots.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ShotProfile:
    """
    Statistical profile of a club on a specific hole.
    Built from good normalized shots.
    """

    course: str
    hole: int
    club: str

    shots: int

    average_forward: float
    average_lateral: float

    std_forward: float
    std_lateral: float

    minimum_forward: float
    maximum_forward: float

    minimum_lateral: float
    maximum_lateral: float

    def __str__(self) -> str:

        return (
            f"{self.course}\n"
            f"Hole {self.hole}\n"
            f"{self.club}\n"
            f"----------------------------------------\n"
            f"Shots              : {self.shots}\n"
            f"Forward average    : {self.average_forward:6.1f} m\n"
            f"Forward std        : {self.std_forward:6.1f} m\n"
            f"Lateral average    : {self.average_lateral:6.1f} m\n"
            f"Lateral std        : {self.std_lateral:6.1f} m"
        )

    def group_shots(
    shots: list[NormalizedShot],
) -> dict[tuple[str, int, str], list[NormalizedShot]]: