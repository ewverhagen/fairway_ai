"""
Test shot dispersion.
"""

from fairway_ai.database import Database
from fairway_ai.dispersion import DispersionAnalyzer
from fairway_ai.reference import ReferenceAnalyzer
from fairway_ai.repository import Repository
from fairway_ai.vector import (
    NormalizedShot,
    ShotVector,
)


def main() -> None:

    database = Database()
    repository = Repository(database)

    reference = ReferenceAnalyzer(repository)
    analyzer = DispersionAnalyzer(repository)

    normalized: list[NormalizedShot] = []

    for shot in repository.get_shots_with_rounds():

        if shot.club != "Driver":
            continue

        if not shot.good:
            continue

        vector = ShotVector.from_shot_with_round(
            shot
        )

        reference_bearing = reference.bearing(
            shot.course,
            shot.hole,
        )

        normalized.append(
            NormalizedShot.from_vector(
                vector=vector,
                course=shot.course,
                reference_bearing=reference_bearing,
            )
        )

    print()
    print("=" * 70)
    print("OUTLIER SHOTS")
    print("=" * 70)
    print()

    found = False

    for shot in normalized:

        if (
            shot.forward < -50
            or abs(shot.lateral) > 100
        ):
            found = True

            print(
                f"{shot.course:<35}"
                f"H{shot.hole:<2}   "
                f"R{shot.round_id:<5}   "
                f"{shot.club:<10}   "
                f"F={shot.forward:7.1f}   "
                f"L={shot.lateral:7.1f}"
            )

    if not found:
        print("No outliers found.")

    dispersion = analyzer.analyze(
        club="Driver",
        good=True,
    )

    print()
    print("=" * 70)
    print("DRIVER DISPERSION")
    print("=" * 70)
    print()

    print(f"Shots            : {dispersion.shots}")
    print()

    print(f"Average forward  : {dispersion.average_forward:7.1f} m")
    print(f"Average lateral  : {dispersion.average_lateral:7.1f} m")
    print()

    print(f"Std forward      : {dispersion.std_forward:7.1f} m")
    print(f"Std lateral      : {dispersion.std_lateral:7.1f} m")
    print()

    print(f"Max forward      : {dispersion.max_forward:7.1f} m")
    print(f"Min forward      : {dispersion.min_forward:7.1f} m")
    print()

    print(f"Max left         : {dispersion.max_left:7.1f} m")
    print(f"Max right        : {dispersion.max_right:7.1f} m")
    print()

    print(f"95% width        : {dispersion.width_95:7.1f} m")
    print(f"95% depth        : {dispersion.depth_95:7.1f} m")
    print()


if __name__ == "__main__":
    main()