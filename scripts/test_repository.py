from fairway_ai.database import Database
from fairway_ai.repository import Repository

db = Database()

repo = Repository(db)

print()

print("Rounds:", repo.round_count())
print("Shots :", repo.shot_count())

print()

driver = repo.get_driver_shots()

print("Driver shots:", len(driver))

print()

for shot in driver[:10]:
    print(shot)

db.close()