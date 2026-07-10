from fairway_ai.database import Database

db = Database()

print("\nRounds:")

count = db.execute(
    "SELECT COUNT(*) FROM rounds"
).fetchone()[0]

print(count)

print("\nShots:")

count = db.execute(
    "SELECT COUNT(*) FROM shots"
).fetchone()[0]

print(count)

print("\nTop 10 clubs:")

rows = db.execute("""
SELECT
    club,
    COUNT(*)
FROM shots
GROUP BY club
ORDER BY COUNT(*) DESC
""").fetchall()

for club, shots in rows:
    print(f"{club:15} {shots}")

db.close()