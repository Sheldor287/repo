from pathlib import Path
import os, cfbd, json, certifi
from datetime import datetime, date
from sqlalchemy import create_engine
from dotenv import load_dotenv
import cfbd


DATA_PATH = Path(__file__).parents[2] / "data"

SAVE_PATHS = {
    "teams": "teams.json",
    "conferences": "conferences.json", 
    "games": "games.json",
    "plays": "plays.json"
}

APIS = [
    (cfbd.api.teams_api.TeamsApi, "get_teams"),
    (cfbd.api.conferences_api.ConferencesApi, "get_conferences"),
    (cfbd.api.games_api.GamesApi, "get_games"),
    #(cfbd.api.plays_api.PlaysApi, "get_plays")
]


def set_client():
    config = cfbd.Configuration(access_token=os.getenv("CFB_API"))
    config.ssl_ca_cert = certifi.where()
    return cfbd.ApiClient(config)

def set_engine():
    return create_engine(os.getenv("PG_CONN_CBF"))

def serialize_datetime(obj):
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} is not JSON serializable")

def save_as_json(data, file_path):
    with open(file_path, "w") as f:
        json.dump([data.to_dict() for data in data], f, indent=2, default=serialize_datetime)


if __name__ == "__main__":
    load_dotenv()
    api_client = set_client()
    for api_class, method_name in APIS:
        api_instance = api_class(api_client)
        method = getattr(api_instance, method_name)
        data = method()
        save_as_json(data, DATA_PATH / SAVE_PATHS[method_name.replace("get_", "")])
