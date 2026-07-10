"""
Import all cached Golf4Watch rounds into the Fairway AI database.
"""

from getpass import getpass

from fairway_ai.client import Golf4WatchClient
from fairway_ai.database import Database
from fairway_ai.importer import Importer
from fairway_ai.parser import parse_rounds
from fairway_ai.schema import create_schema


def main() -> None:
    print("=== Fairway AI Import ===\n")

    #
    # Login
    #
    email = input("Email: ")
    password = getpass("Password: ")

    client = Golf4WatchClient()

    print("\nLogging in...")
    client.login(email, password)
    print("✓ Login successful")

    #
    # Download ALL round overview pages.
    #
    print("\nDownloading rounds overview...")

    summaries = []

    for html in client.get_all_rounds_pages():
        summaries.extend(parse_rounds(html))

    print(f"Found {len(summaries)} rounds.")

    #
    # Open database.
    #
    db = Database()

    print("Creating database schema...")
    create_schema(db)

    #
    # Import cached HTML.
    #
    importer = Importer(db)

    importer.import_directory(summaries)

    db.close()

    print("\n🎉 Database import completed successfully.")


if __name__ == "__main__":
    main()