from getpass import getpass

from fairway_ai.client import Golf4WatchClient
from fairway_ai.parser import parse_rounds

email = input("Email: ")
password = getpass("Password: ")

client = Golf4WatchClient()

print("Logging in...")
client.login(email, password)

print("✓ Login successful")

html = client.get_rounds_page()

rounds = parse_rounds(html)

print(f"\nFound {len(rounds)} rounds\n")

for summary in rounds:
    print(
        f"{summary.id} | "
        f"{summary.played_at.date()} | "
        f"{summary.course} | "
        f"{summary.score}"
    )
print("\nDownloading first round...")

first_round = rounds[0]

html = client.get_round_page(first_round.id)

with open(
    f"data/round_{first_round.id}.html",
    "w",
    encoding="utf-8",
) as f:
    f.write(html)

print(f"Saved data/round_{first_round.id}.html")

from fairway_ai.parser import parse_shots

print("\nDownloading first round...")

html = client.get_round_page(rounds[0].id)

shots = parse_shots(html)

print(f"\nFound {len(shots)} shots\n")

for shot in shots[:10]:
    print(shot)

from fairway_ai.analytics import club_statistics

print("\nClub statistics\n")

stats = club_statistics(shots)

for stat in stats:
    print(
        f"{stat.club:12}"
        f" {stat.shots:2} shots"
        f" | avg {stat.average_distance:6.1f} m"
        f" | longest {stat.longest_distance:3} m"
        f" | good {stat.good_percentage:5.1f}%"
    )