from fairway_ai.api import API
from fairway_ai.repository import Repository
from fairway_ai.database import Database


database = Database()

repository = Repository(
    database
)

api = API(
    repository
)


data = api.round_detail(
    "334875"
)


print("SUMMARY")
print(data["summary"])


print("\nFIRST HOLE")
print(data["holes"][0])


print("\nFIRST SHOT")
print(data["shots"][0])
