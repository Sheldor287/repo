import json 
from pathlib import Path
from pymongo import MongoClient

BATCH_SIZE = 1000
DATABASE_NAME = "bible"
CONNECTION_STRING = "mongodb://localhost:27017"
DATA_PATH = Path(__file__).parents[2] / "bible"

client = MongoClient(CONNECTION_STRING)
db = client[DATABASE_NAME]

class JsonBibleTransformer:
    @staticmethod
    def unpack_fields(record):
        record.update(record.pop("fields", {}))
        return record

    @staticmethod
    def unpack_fields_list(records):
        return [JsonBibleTransformer.unpack_fields(record) for record in records]
    

def get_files():
    return sorted(list(DATA_PATH.glob("*.json")))

def import_json(file_path):
    collection_name = file_path.stem
    collection = db[collection_name]
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    _verify_jsonarray(data)
    data = JsonBibleTransformer.unpack_fields_list(data)
    for i in range(0, len(data), BATCH_SIZE):
        batch = data[i:i + BATCH_SIZE]
        collection.insert_many(batch)
    print(f"Imported {len(data)} records into collection '{collection_name}'")
    
def _verify_jsonarray(records):
    if not isinstance(records, list):
        raise ValueError("Expected a JSON array")
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Each element in the array must be a JSON object")
    return True    

def main():
    client.admin.command("ping")
    print("Connected to MongoDB")
    files = get_files()
    try:
        for file_path in files:
            import_json(file_path)

        print(f"Database: {DATABASE_NAME}")
        print("Collections:")
        print(db.list_collection_names())
    except Exception as e:
        print(f"Error importing files: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    main()