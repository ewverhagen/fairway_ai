"""
Reference directions for golf holes.
"""

from __future__ import annotations

import math

from fairway_ai.geometry import (
    bearing,
    latlon_to_xy,
)
from fairway_ai.repository import Repository


class ReferenceAnalyzer:
    """
    Calculates the reference direction for a hole.

    The reference direction is the circular mean of all
    GOOD first shots played on that hole.
    """

    def __init__(
        self,
        repository: Repository,
    ):
        self._repository = repository

    def bearing(
        self,
        course: str,
        hole: int,
    ) -> float:
        """
        Return the average bearing for a hole.
        """

        shots = self._repository.get_first_shots_with_rounds()

        bearings: list[float] = []

        for shot in shots:

            if shot.course != course:
                continue

            if shot.hole != hole:
                continue

            if not shot.good:
                continue

            x, y = latlon_to_xy(
                shot.lat_start,
                shot.lon_start,
                shot.lat_end,
                shot.lon_end,
            )

            shot_bearing = bearing(x, y)

            bearings.append(math.radians(shot_bearing))

        if not bearings:
            raise ValueError(
                f"No good first shots for {course} hole {hole}"
            )

        x = sum(math.cos(angle) for angle in bearings)
        y = sum(math.sin(angle) for angle in bearings)

        angle = math.degrees(math.atan2(y, x))

        if angle < 0:
            angle += 360

        return angle