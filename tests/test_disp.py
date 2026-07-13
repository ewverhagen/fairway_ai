from fairway_ai.database import Database
from fairway_ai.normalized import normalize
from fairway_ai.repository import Repository
from fairway_ai.vector import ShotVector


db = Database()

repo = Repository(db)

shots = repo.get_shots_with_rounds(
    club="Driver",
)

vectors = [
    ShotVector.from_shot_with_round(s)
    for s in shots
]

normalized = normalize(vectors)

print()

print(f"Shots: {len(normalized)}")

print()

for shot in normalized[:20]:
    print(
        shot.round_id,
        shot.hole,
        f"{shot.forward:7.1f}",
        f"{shot.lateral:7.1f}",
    )

db.close()