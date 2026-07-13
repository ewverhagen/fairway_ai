"""
Import cached Golf4Watch HTML rounds into the Fairway AI database.
"""

from __future__ import annotations

from fairway_ai.database import Database
from fairway_ai.importer import Importer
from fairway_ai.schema import create_schema



def main() -> None:

    print("=== Fairway AI Import ===\n")


    #
    # Open database
    #
    db = Database()


    print("Creating database schema...")

    create_schema(
        db
    )


    #
    # Import cached HTML files
    #
    importer = Importer(
        db
    )


    print("\nImporting cached rounds...")


    importer.import_folder(
        "data/html"
    )


    db.close()


    print(
        "\n🎉 Database import completed successfully."
    )



if __name__ == "__main__":

    main()