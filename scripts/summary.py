from fairway_ai.analytics import CareerAnalytics
from fairway_ai.database import Database
from fairway_ai.repository import Repository
from fairway_ai.summary import SummaryReport


def main():

    db = Database()

    repo = Repository(db)

    analytics = CareerAnalytics(repo)

    report = SummaryReport(analytics)

    report.print()

    db.close()


if __name__ == "__main__":
    main()