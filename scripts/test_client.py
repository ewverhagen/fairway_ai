from getpass import getpass

from fairway_ai.client import Golf4WatchClient

email = input("Email: ")
password = getpass("Password: ")

client = Golf4WatchClient()

print("Logging in...")

client.login(email, password)

print("✓ Login successful")

print("\nDownloading rounds page...")

html = client.get_rounds_page()

print(f"Downloaded {len(html):,} characters")

print("\nFirst 500 characters:\n")
print(html[:500])