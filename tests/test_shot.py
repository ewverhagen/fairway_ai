"""
Verify the strokes engine.

Shows:

- Hole decomposition
- Dataset quality
- Tee club distribution
- Approach club distribution
"""

from collections import Counter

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
    print("Usable Hole Analysis")
    print("====================")
    print()

    shown = 0

    tee_counter = Counter()
    approach_counter = Counter()

    total_approach = 0

    for hole in result.holes:

        if not hole.usable:

            continue

        shown += 1

        if shown <= 20:

            print(
                f"Round {hole.round_id} "
                f"Hole {hole.hole}"
            )

            print(
                f"  Par            : {hole.par}"
            )

            print(
                f"  Score          : {hole.score}"
            )

            print(
                f"  Putts          : {hole.putts}"
            )

            print(
                f"  Tracked Shots  : {hole.tracked_count}"
            )

            print(
                f"  Missing Shots  : {hole.missing_shots}"
            )

            print()

            if hole.tee_shot:

                print(
                    "  Tee Game"
                )

                print(
                    f"      {hole.tee_shot.club:<18}"
                    f"{hole.tee_shot.distance:>4} m"
                )

            else:

                print(
                    "  Tee Game"
                )

                print(
                    "      None"
                )

            print()

            print(
                "  Approach"
            )

            if hole.approach_shots:

                for i, shot in enumerate(

                    hole.approach_shots,

                    start=1

                ):

                    print(

                        f"      {i}. "

                        f"{shot.club:<18}"

                        f"{shot.distance:>4} m"

                    )

            else:

                print(
                    "      None"
                )

            print()

        #
        # Statistics
        #

        if hole.tee_shot:

            tee_counter[
                hole.tee_shot.club
            ] += 1

        total_approach += len(
            hole.approach_shots
        )

        for shot in hole.approach_shots:

            approach_counter[
                shot.club
            ] += 1

    print("=" * 60)
    print()

    print(
        f"Total Holes      : {len(result.holes)}"
    )

    print(
        f"Usable Holes     : {result.usable_holes}"
    )

    print(
        f"Skipped Holes    : {result.skipped_holes}"
    )

    print()

    print(
        f"Dataset Quality  : "
        f"{result.usable_holes / len(result.holes) * 100:.1f}%"
    )

    print()

    print(
        f"Average Approach Shots : "
        f"{total_approach / result.usable_holes:.2f}"
    )

    print()

    print("Tee Club Distribution")
    print("---------------------")

    for club, count in tee_counter.most_common():

        print(
            f"{club:<20}{count:>5}"
        )

    print()

    print("Approach Club Distribution")
    print("--------------------------")

    for club, count in approach_counter.most_common():

        print(
            f"{club:<20}{count:>5}"
        )

    print()

    #
    # Sanity checks
    #

    print("Sanity Checks")
    print("-------------")

    putter = approach_counter.get(
        "Putter",
        0
    )

    short_driver = 0

    for hole in result.holes:

        if not hole.usable:

            continue

        if (

            hole.tee_shot
            and hole.tee_shot.club == "Driver"
            and hole.tee_shot.distance < 20

        ):

            short_driver += 1

    print(
        f"Putters in approach : {putter}"
    )

    print(
        f"Drivers <20 m       : {short_driver}"
    )

    if putter == 0:

        print(
            "✓ No tracked putts"
        )

    else:

        print(
            "✗ Putters remain"
        )

    if short_driver == 0:

        print(
            "✓ No short-driver artefacts"
        )

    else:

        print(
            "✗ Short drivers remain"
        )

    print()


if __name__ == "__main__":

    main()
