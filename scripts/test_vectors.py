from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.vector import ShotVector


def main():

    db = Database()

    try:

        repo = Repository(db)

        print()
        print("=" * 70)
        print("SHOT VECTORS")
        print("=" * 70)
        print()

        for shot in repo.get_driver_shots()[:10]:

            vector = ShotVector.from_shot(shot)

            print(vector)

    finally:
        db.close()


if __name__ == "__main__":
    main()