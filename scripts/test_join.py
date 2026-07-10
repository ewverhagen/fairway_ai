from fairway_ai.database import Database
from fairway_ai.repository import Repository

db = Database()

repo = Repository(db)

shots = repo.get_shots_with_rounds(
    club="Driver",
    good=True,
)

print(f"{len(shots)} good driver shots\n")

for shot in shots[:10]:

    print(
        shot.played_at.date(),
        shot.course,
        shot.score,
        f"{shot.distance}m",
    )

db.close()