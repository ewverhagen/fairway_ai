"""
Core domain models for Fairway AI.

These models represent golf concepts only.
They are intentionally independent from:
- HTTP
- HTML
- SQLite
- Golf4Watch
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class RoundSummary:
    id: int
    played_at: datetime
    course: str
    score: int


@dataclass(slots=True)
class Shot:
    id: int
    hole: int
    club: str
    distance: int
    good: bool

    lat_start: float
    lon_start: float

    lat_end: float
    lon_end: float

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class ShotWithRound:
    """
    A shot enriched with round information.
    """

    id: int

    hole: int
    hole_index: int

    club: str
    distance: int
    good: bool

    lat_start: float
    lon_start: float

    lat_end: float
    lon_end: float

    round_id: int
    played_at: datetime
    course: str
    score: int

@dataclass(slots=True)
class NormalizedShot:
    """
    A golf shot expressed in a local coordinate system.

    forward:
        Distance along the intended shot direction.

    lateral:
        Distance left (-) or right (+) of the intended shot direction.
    """

    club: str

    forward: float
    lateral: float

    distance: float
    good: bool