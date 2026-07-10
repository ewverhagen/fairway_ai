from fairway_ai.analytics import CareerAnalytics
from fairway_ai.database import Database
from fairway_ai.progress import ClubProgressReport
from fairway_ai.repository import Repository


def main():

    db = Database()

    try:
        repo = Repository(db)
        analytics = CareerAnalytics(repo)

        report = ClubProgressReport(
            analytics,
            "Driver",
        )

        report.print()

    finally:
        db.close()


if __name__ == "__main__":
    main()