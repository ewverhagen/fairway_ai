"""
Database schema for Fairway AI.
"""

from fairway_ai.database import Database


def create_schema(db: Database) -> None:
    """Create all database tables."""

    db.execute("""
    CREATE TABLE IF NOT EXISTS rounds (
        id INTEGER PRIMARY KEY,
        played_at TEXT NOT NULL,
        course TEXT NOT NULL,
        score INTEGER NOT NULL
    );
    """)

    db.execute("""
    CREATE TABLE IF NOT EXISTS shots (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        golf4watch_id INTEGER,

        round_id INTEGER NOT NULL,
        hole INTEGER NOT NULL,

        club TEXT NOT NULL,
        distance INTEGER NOT NULL,
        good INTEGER NOT NULL,

        lat_start REAL,
        lon_start REAL,
        lat_end REAL,
        lon_end REAL,

        FOREIGN KEY(round_id)
            REFERENCES rounds(id)
    );
    """)

    db.commit()