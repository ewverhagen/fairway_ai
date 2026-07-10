from collections import defaultdict

from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main():

    db = Database()

    try:

        repo = Repository(db)

        shots = repo.get_shots_with_rounds(
            club="Driver",
        )

        groups = defaultdict(list)

        for shot in shots:
            groups[(shot.round_id, shot.hole)].append(shot)

        for (round_id, hole), shots in groups.items():

            if len(shots) < 2:
                continue

            print()
            print("=" * 70)
            print(
                f"Round {round_id}  Hole {hole}  ({len(shots)} driver shots)"
            )
            print("=" * 70)

            shots.sort(key=lambda s: s.id)

            for shot in shots:

                print(
                    f"Shot {shot.id:4}   "
                    f"{shot.distance:4} m   "
                    f"good={shot.good:<5}   "
                    f"start=({shot.lat_start:.8f}, {shot.lon_start:.8f})"
                )

    finally:
        db.close()


if __name__ == "__main__":
    main()