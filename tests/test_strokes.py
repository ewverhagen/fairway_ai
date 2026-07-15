"""
Manual test for the Strokes Analyzer.
"""

from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.strokes import StrokesAnalyzer


def main():

    db = Database()

    repository = Repository(
        db
    )

    analyzer = StrokesAnalyzer(
        repository
    )

    result = analyzer.analyze()

    print()

    print("Strokes Breakdown")
    print("-----------------")

    print(
        f"Tee Game : {result.tee_game:+.2f}"
    )

    print(
        f"Approach: {result.approach:+.2f}"
    )

    print(
        f"Putting : {result.putting:+.2f}"
    )

    print()

    overall = (

        result.tee_game

        + result.approach

        + result.putting

    )

    print(
        f"Overall : {overall:+.2f}"
    )

    print()


if __name__ == "__main__":

    main()
