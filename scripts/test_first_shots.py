from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main():

    repo = Repository(Database())

    shots = repo.get_first_shots_with_rounds()

    print()
    print("=" * 70)
    print("FIRST SHOTS")
    print("=" * 70)
    print()

    current_round = None

    for shot in shots:

        if shot.round_id != current_round:
            current_round = shot.round_id
            print()
            print(f"Round {shot.round_id} - {shot.course}")
            print("-" * 70)

        print(
            f"Index {shot.hole_index:2}   "
            f"Hole {shot.hole:2}   "
            f"{shot.club:<15} "
            f"{shot.distance:4} m   "
            f"good={int(shot.good)}"
        )


if __name__ == "__main__":
    main()