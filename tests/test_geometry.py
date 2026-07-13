from fairway_ai.geometry import (
    bearing,
    distance,
    latlon_to_xy,
)

from fairway_ai.database import Database
from fairway_ai.repository import Repository


def main():

    db = Database()

    try:

        repo = Repository(db)

        shot = repo.get_driver_shots()[0]

        x, y = latlon_to_xy(
            shot.lat_start,
            shot.lon_start,
            shot.lat_end,
            shot.lon_end,
        )

        print()

        print("Driver Shot")
        print("----------------------------")

        print(f"Recorded distance : {shot.distance} m")
        print(f"Calculated length : {distance(x, y):.1f} m")
        print(f"Bearing           : {bearing(x, y):.1f}°")

        print(f"x = {x:.1f} m")
        print(f"y = {y:.1f} m")

    finally:
        db.close()


if __name__ == "__main__":
    main()