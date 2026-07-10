"""
Test vector normalization.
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

    print()
    print("=" * 70)
    print("NORMALIZED DRIVER SHOTS")
    print("=" * 70)
    print()

    accepted = 0
    skipped = 0

    for shot in repository.get_shots_with_rounds():

        if shot.club != "Driver":
            continue

        vector = ShotVector.from_shot_with_round(
            shot
        )

        try:
            reference = analyzer.bearing(
                shot.course,
                shot.hole,
            )

        except ValueError:
            skipped += 1
            continue

        normalized = NormalizedShot.from_vector(
            vector=vector,
            course=shot.course,
            reference_bearing=reference,
        )

        if normalized is None:
            skipped += 1
            continue

        accepted += 1

        print(
            f"{shot.course:<35}"
            f"H{shot.hole:<2}   "
            f"R{shot.round_id:<6}"
            f"bearing={vector.bearing:7.1f}°   "
            f"forward={normalized.forward:7.1f}   "
            f"lateral={normalized.lateral:7.1f}"
        )

    print()
    print("-" * 70)
    print(f"Accepted shots : {accepted}")
    print(f"Skipped shots  : {skipped}")
    print()


if __name__ == "__main__":
    main()