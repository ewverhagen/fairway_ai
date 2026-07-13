from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main():

    db = Database()

    try:

        repo = Repository(db)

        round_id = 308666
        hole = 1

        shots = [
            s
            for s in repo.get_shots_with_rounds(club="Driver")
            if s.round_id == round_id and s.hole == hole
        ]

        print()
        print("=" * 70)
        print(f"ROUND {round_id}  HOLE {hole}")
        print("=" * 70)
        print()

        print(f"Shots: {len(shots)}")
        print()

        for shot in shots:

            print(f"Shot ID : {shot.id}")
            print(f"Course  : {shot.course}")
            print(f"Date    : {shot.played_at}")
            print(f"Club    : {shot.club}")
            print(f"Distance: {shot.distance}")
            print(f"Good    : {shot.good}")

            print()

            print(f"Start : ({shot.lat_start}, {shot.lon_start})")
            print(f"End   : ({shot.lat_end}, {shot.lon_end})")

            print("-" * 70)

    finally:
        db.close()


if __name__ == "__main__":
    main()