from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main():

    db = Database()

    try:

        repo = Repository(db)

        shots = repo.get_shots_with_rounds(
            club="Driver",
        )

        print()

        print(f"Driver shots: {len(shots)}")

        print()

        for shot in shots[:10]:
            print(shot)

    finally:
        db.close()


if __name__ == "__main__":
    main()