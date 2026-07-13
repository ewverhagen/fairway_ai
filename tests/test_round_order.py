from fairway_ai.database import Database

db = Database()

round_id = 308666

rows = db.execute(
    """
    SELECT
        id,
        hole,
        club,
        distance,
        good
    FROM shots
    WHERE round_id = ?
    ORDER BY id
    """,
    [round_id],
).fetchall()

print()
print(f"Round {round_id}")
print("-" * 60)

for row in rows:
    print(
        f"{row[0]:4}   "
        f"H{row[1]:2}   "
        f"{row[2]:15} "
        f"{row[3]:4} m   "
        f"good={row[4]}"
    )