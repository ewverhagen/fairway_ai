"""
Verify API Performance Index.
"""

from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.api import API


def main():

    db = Database()

    repository = Repository(
        db
    )

    api = API(
        repository
    )

    index = api.performance_index()

    print()

    print("Performance Index API")
    print("=====================")

    print()

    print(index)

    print()

    print("Last Round")

    print(index.last_round)

    print()

    print("Recent")

    print(index.recent)

    print()

    print("Overall")

    print(index.overall)

    print()

    print("✓ API working")


if __name__ == "__main__":

    main()
