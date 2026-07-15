"""
Verify the Strokes Gained benchmark engine.
"""

from collections import Counter

from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.strokes import StrokesAnalyzer
from fairway_ai.benchmarks import BENCHMARKS


# ---------------------------------------------------------
# Main
# ---------------------------------------------------------

def main():

    db = Database()

    repository = Repository(
        db
    )

    analyzer = StrokesAnalyzer(
        repository
    )

    strokes = analyzer.analyze()

    engine = BENCHMARKS.strokes_gained

    engine.build(
        strokes.holes
    )

    print()

    print(
        "Strokes Gained Benchmark Report"
    )

    print(
        "================================"
    )

    print()

    print(
        f"Total Holes      : {len(strokes.holes)}"
    )

    print(
        f"Usable Holes     : {strokes.usable_holes}"
    )

    print(
        f"Tee Benchmarks   : {len(engine.tee)}"
    )

    print(
        f"Approach Benchmarks : {len(engine.approach)}"
    )

    print()

    #
    # Tee Summary
    #

    print(
        "Tee Clubs"
    )

    print(
        "---------"
    )

    tee_counts = Counter()

    tee_samples = Counter()

    for benchmark in engine.tee:

        tee_counts[
            benchmark.club
        ] += 1

        tee_samples[
            benchmark.club
        ] += benchmark.samples

    for club in sorted(
        tee_counts
    ):

        print(

            f"{club:<18}"

            f"Buckets "

            f"{tee_counts[club]:>2}"

            f"   "

            f"Samples "

            f"{tee_samples[club]:>3}"

        )

    print()

    #
    # Approach Summary
    #

    print(
        "Approach Clubs"
    )

    print(
        "--------------"
    )

    approach_counts = Counter()

    approach_samples = Counter()

    for benchmark in engine.approach:

        approach_counts[
            benchmark.club
        ] += 1

        approach_samples[
            benchmark.club
        ] += benchmark.samples

    for club in sorted(
        approach_counts
    ):

        print(

            f"{club:<18}"

            f"Buckets "

            f"{approach_counts[club]:>2}"

            f"   "

            f"Samples "

            f"{approach_samples[club]:>3}"

        )

    print()

    #
    # Driver Benchmarks
    #

    print(
        "Driver Benchmarks"
    )

    print(
        "-----------------"
    )

    for benchmark in sorted(

        engine.tee,

        key=lambda b: (

            b.club,

            b.min_distance,

        ),

    ):

        if benchmark.club != "Driver":

            continue

        print(

            f"{benchmark.min_distance:>3}"

            "-"

            f"{benchmark.max_distance:<3}"

            f"   "

            f"Remaining "

            f"{benchmark.expected_remaining:.2f}"

            f"   "

            f"({benchmark.samples})"

        )

    print()

    #
    # Lob Wedge Benchmarks
    #

    print(
        "Lob Wedge Benchmarks"
    )

    print(
        "--------------------"
    )

    for benchmark in sorted(

        engine.approach,

        key=lambda b: (

            b.club,

            b.min_distance,

        ),

    ):

        if benchmark.club != "Lob Wedge":

            continue

        print(

            f"{benchmark.min_distance:>3}"

            "-"

            f"{benchmark.max_distance:<3}"

            f"   "

            f"Remaining "

            f"{benchmark.expected_remaining:.2f}"

            f"   "

            f"({benchmark.samples})"

        )

    print()

    #
    # Lookup Tests
    #

    print(
        "Lookup Tests"
    )

    print(
        "------------"
    )

    tests = [

        ("Driver", 183),

        ("Driver", 212),

        ("Driver", 227),

        ("7 Iron", 145),

        ("8 Iron", 136),

        ("Gap Wedge", 72),

        ("Lob Wedge", 24),

    ]

    for club, distance in tests:

        tee = engine.expected_tee(

            club,

            distance,

        )

        approach = engine.expected_approach(

            club,

            distance,

        )

        print()

        print(

            f"{club:<18}"

            f"{distance:>4} m"

        )

        print(

            f"  Tee      : {tee}"

        )

        print(

            f"  Approach : {approach}"

        )

    print()

    #
    # Largest Tee Buckets
    #

    print(
        "Largest Tee Buckets"
    )

    print(
        "-------------------"
    )

    for benchmark in sorted(

        engine.tee,

        key=lambda b: b.samples,

        reverse=True,

    )[:10]:

        print(

            f"{benchmark.club:<18}"

            f"{benchmark.min_distance:>3}"

            "-"

            f"{benchmark.max_distance:<3}"

            f"  "

            f"{benchmark.samples:>3}"

        )

    print()

    #
    # Largest Approach Buckets
    #

    print(
        "Largest Approach Buckets"
    )

    print(
        "------------------------"
    )

    for benchmark in sorted(

        engine.approach,

        key=lambda b: b.samples,

        reverse=True,

    )[:10]:

        print(

            f"{benchmark.club:<18}"

            f"{benchmark.min_distance:>3}"

            "-"

            f"{benchmark.max_distance:<3}"

            f"  "

            f"{benchmark.samples:>3}"

        )

    print()

    #
    # Sanity Checks
    #

    print(
        "Sanity Checks"
    )

    print(
        "-------------"
    )

    short_drivers = [

        benchmark

        for benchmark in engine.tee

        if (

            benchmark.club == "Driver"

            and

            benchmark.max_distance <= 149

        )

    ]

    print(

        f"Short Driver Buckets : "

        f"{len(short_drivers)}"

    )

    if short_drivers:

        print(
            "✗ Short-driver filter failed"
        )

    else:

        print(
            "✓ Short drivers removed"
        )

    invalid = [

        benchmark

        for benchmark in (

            engine.tee

            + engine.approach

        )

        if benchmark.samples < 3

    ]

    print(

        f"Small Sample Buckets : "

        f"{len(invalid)}"

    )

    if invalid:

        print(
            "✗ Sample filter failed"
        )

    else:

        print(
            "✓ Sample filter working"
        )

    negatives = [

        benchmark

        for benchmark in (

            engine.tee

            + engine.approach

        )

        if benchmark.expected_remaining < 0

    ]

    print(

        f"Negative Benchmarks : "

        f"{len(negatives)}"

    )

    if negatives:

        print(
            "✗ Negative values found"
        )

    else:

        print(
            "✓ All benchmark values valid"
        )

    print()


if __name__ == "__main__":

    main()
