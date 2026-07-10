from fairway_ai.database import Database
from fairway_ai.schema import create_schema

db = Database()

create_schema(db)

print("Database created.")

db.close()