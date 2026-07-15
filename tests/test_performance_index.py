"""
Verify the Performance Index.

Compares:

- Last round
- Recent form
- Overall

for

- Tee Game
- Approach
- Putting
"""

from fairway_ai.database import Database
from fairway_ai.repository import Repository

from fairway_ai.performance import PerformanceAnalyzer
from fairway_ai.performance_index import PerformanceIndexAnalyzer


def print_row(title, row):

    print(
        f"{title:<12}"
        f"{row.tee_game:>8.2f}"
        f"{row.approach:>10.2f}"
        f"{row.putting:>10.2f}"
    )


def main():

    db = Database()

    repository = Repository(db)

    #
    # Calculate performance statistics
    #

    performance = PerformanceAnalyzer(
        repository
    )

    stats = performance.analyze()

    #
    # Build performance index
    #

    analyzer = PerformanceIndexAnalyzer(
        stats
    )

    index = analyzer.analyze()

    #
    # Report
    #

    print()

    print("Performance Index")
    print("=================")

    print()

    print(
        f"{'':12}"
        f"{'Tee':>8}"
        f"{'Approach':>10}"
        f"{'Putting':>10}"
    )

    print("-" * 42)

    print_row(
        "Last Round",
        index.last_round,
    )

    print_row(
        "Recent",
        index.recent,
    )

    print_row(
        "Overall",
        index.overall,
    )

    print()

    print("Raw Statistics")
    print("--------------")

    print()

    print(
        f"Driver Average       : {stats.driver_distance:.1f} m"
    )

    print(
        f"Last Driver          : {stats.last_round_driver_distance:.1f} m"
    )

    print(
        f"Recent Driver        : {stats.recent_driver_distance:.1f} m"
    )

    print()

    print(
        f"GIR Average          : {stats.gir:.1f}%"
    )

    print(
        f"Last GIR             : {stats.last_round_gir:.1f}%"
    )

    print(
        f"Recent GIR           : {stats.recent_gir:.1f}%"
    )

    print()

    print(
        f"Green Average        : {stats.green_reached:.1f}%"
    )

    print(
        f"Last Green           : {stats.last_round_green_reached:.1f}%"
    )

    print(
        f"Recent Green         : {stats.recent_green_reached:.1f}%"
    )

    print()

    print(
        f"Putts Average        : {stats.putts_per_hole:.2f}"
    )

    print(
        f"Last Putts           : {stats.last_round_putts:.2f}"
    )

    print(
        f"Recent Putts         : {stats.recent_putts_per_hole:.2f}"
    )

    print()

    print("Interpretation")
    print("--------------")
    print("Positive = Better than your normal game.")
    print("Negative = Worse than your normal game.")
    print("Overall should always be 0.00.")

    print()


if __name__ == "__main__":
    main()
