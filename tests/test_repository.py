from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main():

    db = Database()

    try:

        repo = Repository(db)

        print()

        print(f"Rounds : {repo.round_count()}")
        print(f"Shots  : {repo.shot_count()}")

        print()

        print(f"Driver shots        : {len(repo.get_driver_shots())}")
        print(f"Good driver shots   : {len(repo.get_good_driver_shots())}")
        print(f"200m+ driver shots  : {len(repo.get_long_driver_shots())}")

        print()

        for shot in repo.get_long_driver_shots()[:10]:
            print(shot)

    finally:
        db.close()


if __name__ == "__main__":
    main()