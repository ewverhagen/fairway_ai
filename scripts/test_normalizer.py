from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.vector import ShotVector
from fairway_ai.normalizer import normalize


def main():

    repo = Repository(Database())

    shots = repo.get_shots(
        club="Driver",
        good=True,
        minimum_distance=120,
    )

    print()
    print("=" * 70)
    print("NORMALIZED DRIVER SHOTS")
    print("=" * 70)
    print()

    for shot in shots[:20]:

        vector = ShotVector.from_shot(shot)
        normalized = normalize(vector)

        print(
            f"{shot.distance:4} m   "
            f"bearing={vector.bearing:6.1f}°   "
            f"forward={normalized.forward:7.1f}   "
            f"lateral={normalized.lateral:7.1f}"
        )


if __name__ == "__main__":
    main()