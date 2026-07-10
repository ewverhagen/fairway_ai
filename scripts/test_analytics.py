from fairway_ai.analytics import CareerAnalytics
from fairway_ai.database import Database
from fairway_ai.repository import Repository

db = Database()

repo = Repository(db)

analytics = CareerAnalytics(repo)

summary = analytics.career_summary()

print("\nCAREER")
print("-------------------------")
print("Rounds :", summary.rounds)
print("Shots  :", summary.total_shots)
print("Average:", f"{summary.average_score:.1f}")
print("Best   :", summary.best_score)
print("Worst  :", summary.worst_score)

print()

driver = analytics.club_statistics("Driver")

print("DRIVER")
print("-------------------------")
print("Shots      :", driver.shots)
print("Average    :", f"{driver.average_distance:.1f} m")
print("Median     :", f"{driver.median_distance:.1f} m")
print("Longest    :", driver.longest_distance)
print("Shortest   :", driver.shortest_distance)
print("Good shots :", driver.good_shots)
print("Good %     :", f"{driver.good_percentage:.1f}")

print()

print("Longest driver shots")

for shot in analytics.longest_shots("Driver", 10):
    print(
        f"{shot.distance:>3} m   "
        f"Hole {shot.hole:>2}   "
        f"{'✓' if shot.good else '✗'}"
    )

db.close()