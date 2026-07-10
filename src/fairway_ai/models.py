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

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class RoundSummary:
    """Summary information shown on the Golf4Watch rounds page."""

    id: int
    played_at: datetime
    course: str
    score: int


@dataclass(slots=True)
class Shot:
    """A single golf shot."""

    hole: int
    club: str
    distance: float

    good: bool

    latitude_start: float | None = None
    longitude_start: float | None = None

    latitude_end: float | None = None
    longitude_end: float |None = None


@dataclass(slots=True)
class Hole:
    """A single hole."""

    number: int
    par: int
    score: int

    putts: int | None = None
    fairway: bool | None = None
    gir: bool | None = None

    shots: list[Shot] = field(default_factory=list)


@dataclass(slots=True)
class Round:
    """A complete golf round."""

    summary: RoundSummary

    holes: list[Hole] = field(default_factory=list)