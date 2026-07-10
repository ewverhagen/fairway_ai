from fairway_ai.database import Database
from fairway_ai.reference import ReferenceAnalyzer
from fairway_ai.repository import Repository


def main():

    repo = Repository(Database())
    reference = ReferenceAnalyzer(repo)

    print()
    print("=" * 70)
    print("REFERENCE BEARINGS")
    print("=" * 70)
    print()

    shots = repo.get_shots_with_rounds(good=True)

    seen = set()

    for shot in shots:

        key = (shot.course, shot.hole)

        if key in seen:
            continue

        seen.add(key)

        bearing = reference.bearing(
            shot.course,
            shot.hole,
        )

        print(
            f"{shot.course:<35}"
            f"Hole {shot.hole:>2}   "
            f"{bearing:6.1f}°"
        )


if __name__ == "__main__":
    main()