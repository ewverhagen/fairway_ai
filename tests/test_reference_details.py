from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.vector import ShotVector
from fairway_ai.reference import ReferenceAnalyzer


COURSE = "Amelisweerd"
HOLE = 10


def main():

    repo = Repository(Database())
    reference = ReferenceAnalyzer(repo)

    print()
    print("=" * 70)
    print("REFERENCE DETAILS")
    print("=" * 70)
    print()

    print(f"Course : {COURSE}")
    print(f"Hole   : {HOLE}")
    print()

    shots = repo.get_shots_with_rounds(good=True)

    seen = set()

    print(
        f"{'Round':>8} "
        f"{'Index':>5} "
        f"{'Shot':>6} "
        f"{'Club':<15} "
        f"{'Bearing':>8}"
    )

    print("-" * 70)

    for shot in shots:

        if shot.course != COURSE:
            continue

        if shot.hole != HOLE:
            continue

        key = (shot.round_id, shot.hole_index)

        if key in seen:
            continue

        seen.add(key)

        vector = ShotVector.from_shot_with_round(shot)

        print(
            f"{shot.round_id:8} "
            f"{shot.hole_index:5} "
            f"{shot.id:6} "
            f"{shot.club:<15} "
            f"{vector.bearing:8.1f}°"
        )

    print("-" * 70)

    print()
    print(
        f"Reference bearing: "
        f"{reference.bearing(COURSE, HOLE):.1f}°"
    )


if __name__ == "__main__":
    main()