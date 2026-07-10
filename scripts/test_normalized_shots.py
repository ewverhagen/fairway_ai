#!/usr/bin/env python3

"""
Test normalization of golf shots.

Shows every good shot expressed relative to the
average direction of that hole.
"""

from fairway_ai.database import Database
from fairway_ai.reference import ReferenceAnalyzer
from fairway_ai.repository import Repository
from fairway_ai.vector import (
    NormalizedShot,
    ShotVector,
)


def main() -> None:

    database = Database()
    repository = Repository(database)

    analyzer = ReferenceAnalyzer(repository)

    shots = repository.get_shots_with_rounds(good=True)

    print()
    print("=" * 70)
    print("NORMALIZED SHOTS")
    print("=" * 70)
    print()

    for shot in shots:

        try:
            reference = analyzer.bearing(
                shot.course,
                shot.hole,
            )

        except ValueError:
            continue

        vector = ShotVector.from_shot_with_round(
            shot
        )

        normalized = NormalizedShot.from_vector(
            vector=vector,
            course=shot.course,
            reference_bearing=reference,
        )

        print(normalized)


if __name__ == "__main__":
    main()