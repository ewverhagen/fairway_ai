"""
Repository layer.

Provides a high-level interface for querying the Fairway AI database.
"""

from __future__ import annotations

from fairway_ai.database import Database
from fairway_ai.models import (
    RoundSummary,
    Shot,
    ShotWithRound,
)


class Repository:
    """
    Repository for reading golf data from SQLite.
    """

    def __init__(self, db: Database):
        """
        Create a new repository.

        Args:
            db:
                An open Database connection.
        """

        self.db = db

    # ---------------------------------------------------------
    # Counts
    # ---------------------------------------------------------

    def round_count(self) -> int:
        """
        Return the number of rounds in the database.
        """

        row = self.db.execute(
            """
            SELECT COUNT(*)
            FROM rounds
            """
        ).fetchone()

        return row[0]

    def shot_count(self) -> int:
        """
        Return the number of shots in the database.
        """

        row = self.db.execute(
            """
            SELECT COUNT(*)
            FROM shots
            """
        ).fetchone()

        return row[0]

    # ---------------------------------------------------------
    # Rounds
    # ---------------------------------------------------------

    def get_rounds(self) -> list[RoundSummary]:
        """
        Return all rounds ordered by date.
        """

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
                    played_at=row[1],
                    course=row[2],
                    score=row[3],
                )
            )

        return rounds

    def get_round(
        self,
        round_id: int,
    ) -> RoundSummary | None:
        """
        Return a single round by its ID.
        """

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
            played_at=row[1],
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
    ) -> list[Shot]:
        """
        Return shots matching the supplied filters.
        """

        sql = """
        SELECT
            id,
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

        if where:
            sql += "\nWHERE " + " AND ".join(where)

        sql += """
        ORDER BY
            round_id,
            hole,
            id
        """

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
    # Shots with rounds
    # ---------------------------------------------------------

    def get_shots_with_rounds(
        self,
        club: str | None = None,
        good: bool | None = None,
        minimum_distance: int | None = None,
        maximum_distance: int | None = None,
    ) -> list[ShotWithRound]:
        """
        Return shots enriched with round information.
        """

        sql = """
        SELECT
            s.id,
            s.hole,
            s.club,
            s.distance,
            s.good,
            s.lat_start,
            s.lon_start,
            s.lat_end,
            s.lon_end,

            r.id,
            r.played_at,
            r.course,
            r.score

        FROM shots AS s

        INNER JOIN rounds AS r
            ON r.id = s.round_id
        """

        where = []
        parameters = []

        if club is not None:
            where.append("s.club = ?")
            parameters.append(club)

        if good is not None:
            where.append("s.good = ?")
            parameters.append(int(good))

        if minimum_distance is not None:
            where.append("s.distance >= ?")
            parameters.append(minimum_distance)

        if maximum_distance is not None:
            where.append("s.distance <= ?")
            parameters.append(maximum_distance)

        if where:
            sql += "\nWHERE " + " AND ".join(where)

        sql += """
        ORDER BY
            r.played_at,
            s.id
        """

        rows = self.db.execute(
            sql,
            parameters,
        ).fetchall()

        shots: list[ShotWithRound] = []

        current_round = None
        hole_index = 0
        last_hole = None

        for row in rows:

            round_id = row[9]
            hole = row[1]

            #
            # New round
            #
            if round_id != current_round:

                current_round = round_id
                hole_index = 1
                last_hole = hole

            #
            # Moved to a different hole
            #
            elif hole != last_hole:

                hole_index += 1
                last_hole = hole

            shots.append(
                ShotWithRound(
                    id=row[0],
                    hole=hole,
                    club=row[2],
                    distance=row[3],
                    good=bool(row[4]),

                    lat_start=row[5],
                    lon_start=row[6],
                    lat_end=row[7],
                    lon_end=row[8],

                    round_id=round_id,
                    played_at=row[10],
                    course=row[11],
                    score=row[12],

                    hole_index=hole_index,
                )
            )

        return shots

    # ---------------------------------------------------------
    # First shots
    # ---------------------------------------------------------

    def get_first_shots_with_rounds(
        self,
    ) -> list[ShotWithRound]:
        """
        Return the first shot played on each hole of every round.

        Assumes get_shots_with_rounds() returns shots in chronological order.
        """

        shots = self.get_shots_with_rounds()

        first_shots: list[ShotWithRound] = []

        current_round_id: int | None = None
        seen_holes: set[int] = set()

        for shot in shots:

            # New round: reset the holes we've seen
            if shot.round_id != current_round_id:
                current_round_id = shot.round_id
                seen_holes.clear()

            # Skip every shot after the first on the same hole
            if shot.hole in seen_holes:
                continue

            seen_holes.add(shot.hole)
            first_shots.append(shot)

        return first_shots

    # ---------------------------------------------------------
    # Convenience methods
    # ---------------------------------------------------------

    def get_all_shots(self) -> list[Shot]:
        """
        Return all shots.
        """
        return self.get_shots()

    def get_driver_shots(self) -> list[Shot]:
        """
        Return all driver shots.
        """
        return self.get_shots(
            club="Driver",
        )

    def get_good_driver_shots(self) -> list[Shot]:
        """
        Return all good driver shots.
        """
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