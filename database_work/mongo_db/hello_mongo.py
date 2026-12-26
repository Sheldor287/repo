from pymongo import MongoClient

# Establish connection
client = MongoClient("mongodb://localhost:27017")

# Test connection
try:
    client.admin.command("ping")
    print("Connected to MongoDB!")

except Exception as e:
    print(f"Connection failed: {e}")

finally:
    client.close()