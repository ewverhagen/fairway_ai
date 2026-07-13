from fairway_ai.database import Database
from fairway_ai.repository import Repository


db = Database()

repo = Repository(db)

print()

print("All shots:", len(repo.get_shots()))

print("Driver:", len(repo.get_shots(club="Driver")))

print("Good drivers:", len(repo.get_shots(
    club="Driver",
    good=True,
)))

print("200m+ drivers:", len(repo.get_shots(
    club="Driver",
    minimum_distance=200,
)))

db.close()