"""
Import cached Golf4Watch HTML into the SQLite database.
"""

from __future__ import annotations

from pathlib import Path

from fairway_ai.database import Database
from fairway_ai.models import RoundSummary
from fairway_ai.parser import parse_shots


class Importer:
    """Imports cached Golf4Watch HTML into SQLite."""

    def __init__(self, db: Database):
        self.db = db

    def import_round(
        self,
        summary: RoundSummary,
        html: str,
    ) -> None:
        """
        Import one round.
        """

        #
        # Insert/update round.
        #
        self.db.execute(
            """
            INSERT OR REPLACE INTO rounds
            (
                id,
                played_at,
                course,
                score
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                summary.id,
                summary.played_at.isoformat(),
                summary.course,
                summary.score,
            ),
        )

        #
        # Remove existing shots for this round.
        #
        self.db.execute(
            """
            DELETE FROM shots
            WHERE round_id = ?
            """,
            (summary.id,),
        )

        #
        # Parse shots.
        #
        shots = parse_shots(html)

        #
        # Insert shots.
        #
        for shot in shots:

            self.db.execute(
                """
                INSERT INTO shots
                (
                    golf4watch_id,
                    round_id,
                    hole,
                    club,
                    distance,
                    good,
                    lat_start,
                    lon_start,
                    lat_end,
                    lon_end
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    shot.id,
                    summary.id,
                    shot.hole,
                    shot.club,
                    shot.distance,
                    int(shot.good),
                    shot.lat_start,
                    shot.lon_start,
                    shot.lat_end,
                    shot.lon_end,
                ),
            )

    def import_directory(
        self,
        summaries: list[RoundSummary],
        html_directory: str = "data/html",
    ) -> None:
        """
        Import every cached HTML file.
        """

        directory = Path(html_directory)

        summary_lookup = {
            summary.id: summary
            for summary in summaries
        }

        html_files = sorted(directory.glob("*.html"))

        print(f"Importing {len(html_files)} cached rounds...\n")

        for index, html_file in enumerate(html_files, start=1):

            round_id = int(html_file.stem)

            summary = summary_lookup.get(round_id)

            if summary is None:
                print(
                    f"[{index:02}/{len(html_files)}] "
                    f"Skipping {round_id} (summary not found)"
                )
                continue

            print(
                f"[{index:02}/{len(html_files)}] "
                f"{summary.course} ({summary.played_at.date()})"
            )

            html = html_file.read_text(
                encoding="utf-8"
            )

            try:
                with self.db.transaction():
                    self.import_round(summary, html)

            except Exception as exc:
                print(f"   ❌ Failed: {exc}")

        print("\n✅ Import complete.")