from fairway_ai.analytics import CareerAnalytics
from fairway_ai.bag import Bag
from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main():

    db = Database()

    try:

        repo = Repository(db)

        analytics = CareerAnalytics(repo)

        bag = Bag(analytics)

        bag.print()

    finally:
        db.close()


if __name__ == "__main__":
    main()