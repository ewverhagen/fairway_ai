"""
Repository layer for Fairway AI.

The repository is the only part of the application that talks directly
to SQLite. Analytics should never execute SQL directly.
"""

from __future__ import annotations

from datetime import datetime

from fairway_ai.database import Database
from fairway_ai.models import RoundSummary, Shot


class Repository:

    def __init__(self, db: Database):
        self.db = db

    # ---------------------------------------------------------
    # Counts
    # ---------------------------------------------------------

    def round_count(self) -> int:
        return self.db.execute(
            "SELECT COUNT(*) FROM rounds"
        ).fetchone()[0]

    def shot_count(self) -> int:
        return self.db.execute(
            "SELECT COUNT(*) FROM shots"
        ).fetchone()[0]

    # ---------------------------------------------------------
    # Rounds
    # ---------------------------------------------------------

    def get_rounds(self) -> list[RoundSummary]:

        rows = self.db.execute(
            """
            SELECT
                id,
                played_at,
                course,
                score
            FROM rounds
            ORDER BY played_at
            """
        ).fetchall()

        rounds = []

        for row in rows:

            rounds.append(
                RoundSummary(
                    id=row[0],
                    played_at=datetime.fromisoformat(row[1]),
                    course=row[2],
                    score=row[3],
                )
            )

        return rounds

    def get_round(
        self,
        round_id: int,
    ) -> RoundSummary | None:

        row = self.db.execute(
            """
            SELECT
                id,
                played_at,
                course,
                score
            FROM rounds
            WHERE id = ?
            """,
            (round_id,),
        ).fetchone()

        if row is None:
            return None

        return RoundSummary(
            id=row[0],
            played_at=datetime.fromisoformat(row[1]),
            course=row[2],
            score=row[3],
        )

    # ---------------------------------------------------------
    # Shots
    # ---------------------------------------------------------

    def get_shots(
        self,
        club: str | None = None,
        good: bool | None = None,
        minimum_distance: int | None = None,
        maximum_distance: int | None = None,
        round_id: int | None = None,
    ) -> list[Shot]:

        sql = """
        SELECT
            golf4watch_id,
            hole,
            club,
            distance,
            good,
            lat_start,
            lon_start,
            lat_end,
            lon_end
        FROM shots
        """

        where = []
        parameters = []

        if club is not None:
            where.append("club = ?")
            parameters.append(club)

        if good is not None:
            where.append("good = ?")
            parameters.append(int(good))

        if minimum_distance is not None:
            where.append("distance >= ?")
            parameters.append(minimum_distance)

        if maximum_distance is not None:
            where.append("distance <= ?")
            parameters.append(maximum_distance)

        if round_id is not None:
            where.append("round_id = ?")
            parameters.append(round_id)

        if where:
            sql += "\nWHERE " + " AND ".join(where)

        sql += "\nORDER BY round_id, hole"

        rows = self.db.execute(
            sql,
            parameters,
        ).fetchall()

        shots = []

        for row in rows:

            shots.append(
                Shot(
                    id=row[0],
                    hole=row[1],
                    club=row[2],
                    distance=row[3],
                    good=bool(row[4]),
                    lat_start=row[5],
                    lon_start=row[6],
                    lat_end=row[7],
                    lon_end=row[8],
                )
            )

        return shots

      # ---------------------------------------------------------
    # Convenience methods
    # ---------------------------------------------------------

    def get_all_shots(self) -> list[Shot]:
        return self.get_shots()

    def get_driver_shots(self) -> list[Shot]:
        return self.get_shots(club="Driver")

    def get_good_driver_shots(self) -> list[Shot]:
        return self.get_shots(
            club="Driver",
            good=True,
        )

    def get_long_driver_shots(
        self,
        minimum_distance: int = 200,
    ) -> list[Shot]:
        """
        Return all driver shots at least the given distance.
        """
        return self.get_shots(
            club="Driver",
            minimum_distance=minimum_distance,
        )