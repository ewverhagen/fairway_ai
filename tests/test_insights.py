from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.insights import InsightsAnalyzer


db = Database()

repo = Repository(
    db
)


analyzer = InsightsAnalyzer(
    repo
)


report = analyzer.analyze()


print("INSIGHTS")
print("----------------")


def print_section(
    title,
    section,
):

    print()

    print(title.upper())
    print("-" * len(title))

    print()

    print("Assessment")
    print("----------")
    print(section.assessment)

    print()

    print("Strength")
    print("--------")
    print(section.strength)

    print()

    print("Opportunity")
    print("-----------")
    print(section.opportunity)

    print()

    print("Practice")
    print("--------")

    for drill in section.practice:

        print("•", drill)


print_section(
    "Tee Game",
    report.tee_game,
)

print_section(
    "Approach",
    report.approach,
)

print_section(
    "Putting",
    report.putting,
)
