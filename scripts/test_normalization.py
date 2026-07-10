from fairway_ai.database import Database
from fairway_ai.normalized import normalize
from fairway_ai.repository import Repository
from fairway_ai.vector import ShotVector


db = Database()

repo = Repository(db)

shots = [
    s
    for s in repo.get_driver_shots()
    if s.hole == 18
]

vectors = [
    ShotVector.from_shot(s)
    for s in shots
]

normalized = normalize(vectors)

print()

print("HOLE 18")

print("-" * 60)

for shot in normalized:

    print(
        f"{shot.forward:7.1f} m   "
        f"{shot.lateral:7.1f} m"
    )

db.close()