from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["bible_test"]
people = db["people"]
person = {
    "name": "David",
    "birthplace": "Bethlehem",
    "relationships": [
        {
            "type": "son_of",
            "person": "Jesse"
        },
        {
            "type": "opposed_by",
            "person": "Saul"
        }
    ]
}
result = people.insert_one(person)
print(result.inserted_id)
client.close()