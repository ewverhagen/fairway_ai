"""
Test club statistics.
"""

from fairway_ai.club import ClubAnalyzer
from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main() -> None:

    database = Database()
    repository = Repository(database)

    analyzer = ClubAnalyzer(repository)

    stats = analyzer.analyze(
        club="Driver",
        good=True,
    )

    print()
    print("=" * 70)
    print("CLUB STATISTICS")
    print("=" * 70)
    print()

    print(f"Club              : {stats.club}")
    print(f"Shots             : {stats.shots}")
    print()

    print(f"Average forward   : {stats.average_forward:7.1f} m")
    print(f"Average lateral   : {stats.average_lateral:7.1f} m")
    print()

    print(f"Std forward       : {stats.std_forward:7.1f} m")
    print(f"Std lateral       : {stats.std_lateral:7.1f} m")
    print()

    print("Forward percentiles")
    print("-------------------")
    print(f" 1%               : {stats.p01_forward:7.1f} m")
    print(f" 5%               : {stats.p05_forward:7.1f} m")
    print(f"50% (median)      : {stats.p50_forward:7.1f} m")
    print(f"95%               : {stats.p95_forward:7.1f} m")
    print(f"99%               : {stats.p99_forward:7.1f} m")
    print()

    print("Lateral percentiles")
    print("-------------------")
    print(f" 1%               : {stats.p01_lateral:7.1f} m")
    print(f" 5%               : {stats.p05_lateral:7.1f} m")
    print(f"50% (median)      : {stats.p50_lateral:7.1f} m")
    print(f"95%               : {stats.p95_lateral:7.1f} m")
    print(f"99%               : {stats.p99_lateral:7.1f} m")
    print()


if __name__ == "__main__":
    main()