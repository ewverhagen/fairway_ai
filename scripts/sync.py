"""
Download all Golf4Watch rounds and cache them locally.
"""

from getpass import getpass

from fairway_ai.client import Golf4WatchClient
from fairway_ai.sync import SyncEngine


def main() -> None:
    print("=== Fairway AI Sync ===\n")

    email = input("Email: ")
    password = getpass("Password: ")

    client = Golf4WatchClient()

    print("\nLogging in...")
    client.login(email, password)
    print("✓ Login successful\n")

    sync = SyncEngine(client)

    # overwrite=True will refresh all cached HTML files.
    sync.download_all_rounds(overwrite=True)


if __name__ == "__main__":
    main()