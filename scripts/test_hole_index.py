from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main():

    db = Database()

    try:

        repo = Repository(db)

        shots = repo.get_shots_with_rounds()

        current_round = None

        print()

        for shot in shots:

            if shot.round_id != current_round:

                current_round = shot.round_id

                print()
                print("=" * 70)
                print(
                    f"Round {shot.round_id} - {shot.course}"
                )
                print("=" * 70)

            print(
                f"Hole {shot.hole:2}   "
                f"Index {shot.hole_index:2}   "
                f"{shot.club:<15}   "
                f"{shot.distance:3} m"
            )

    finally:
        db.close()


if __name__ == "__main__":
    main()