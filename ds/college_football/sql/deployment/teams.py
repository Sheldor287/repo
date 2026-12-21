import uuid, json, os
from pathlib import Path
from processing_constants import RENAMES, DATA_FILES
from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.dialects.postgresql import insert
from dotenv import load_dotenv

""" This module assumes input data is in json form in the data sub-directory"""


TEAM_RENAMES = RENAMES["TEAM_RENAMES"]
LOC_RENAMES = RENAMES["LOC_RENAMES"]
CONF_RENAMES = RENAMES["CONF_RENAMES"]
GAME_RENAMES = RENAMES["GAME_RENAMES"]
gen_uuid = lambda: str(uuid.uuid4())

def rename_keys(data:dict, renames:dict):
    for old_key, new_key in renames.items():
        if old_key in data:
            data[new_key] = data.pop(old_key)
    return data

def insert_teamid(data: dict, team_id: int) -> dict:  
    data['team_id'] = team_id
    return data

def insert_team_name(data: dict) -> dict:
    for item in data.values():
        if "team_name" not in item:
            item["team_name"] = item.get("school", "")
    return data

def get_json(path):
    with open(path, "r") as f:
        return json.load(f)

def rename_teams(data:list) -> list:
    teams = [rename_keys(team, TEAM_RENAMES) for team in data]
    for team in teams:
        if team.get("classification") is None:
            continue
        team["classification"] = team.get("classification").upper() 
    return [team for team in teams if team.get('classification') is not None]

def seperate_struct_items(data: list) -> list:
    # items to remove
    removed_items = {"location": [], "logos": [], "alternate_names": []}
    team_names = [] # not to be removed
    for item in data:
        for key in removed_items:
            if key in item:
                if key == "location":
                    item[key]["team_id"] = item.get("team_id")
                removed_items[key].append(item.pop(key))
        if "team_name" in item:
            team_names.append(item["team_name"])
    # additional cleaning and UUID inserts        
    removed_items['location'] = rename_locations(removed_items['location'])
    return data, removed_items, team_names

def rename_locations(data:list) -> list:
    return [rename_keys(loc, LOC_RENAMES) for loc in data]

def get_unique_conference_data(data: list) -> list:
    seen = set()
    unique_data = []
    for item in data:
        conf_id = item.get("conference_id")
        if conf_id and conf_id not in seen:
            seen.add(conf_id)
            item = process_conference(item)
            unique_data.append(item)
    return unique_data

def process_team(data: dict) -> dict:
    """Retain only approved team fields."""
    return {
        key: value
        for key, value in data.items()
        if key in CONF_RENAMES.values()
    }

def process_conference(data: dict) -> dict:
    """Remove team-specific fields and retain approved conference fields."""
    data = data.copy()
    data["has_divisions"] = data.get("conferenceDivision") not in ["null", None]
    for key in ["team_id", "team_name", "start_year", "end_year", "conferenceDivision"]:
        data.pop(key, None)
    return {
        key: value
        for key, value in data.items()
        if key in CONF_RENAMES.values()
    }

def get_all_conference_data(data: list) -> tuple[list, list]:
    """Return valid team records and unique conference records."""
    data = [rename_keys(item, CONF_RENAMES) for item in data]
    for item in data:
        if item.get("classification") is not None:
            item["classification"] = item["classification"].upper()
    # Retain teams with valid IDs and approved fields.
    team_data = [process_team(team) for team in data if team.get("team_id") is not None]
    # Extract and process unique conferences.
    conference_data = get_unique_conference_data(data)
    conference_data = [process_conference(conference) for conference in conference_data]
    return team_data, conference_data

def repack_team_data(team_data: list, new_content: list, valid_ids: list) -> list:
    if len(team_data) != len(new_content):
        raise ValueError("team_data and new_content must have the same length.")
    data = {
        team_data[i].get("team_id"): new_content[i] 
        for i in range(len(team_data)) if team_data[i].get("team_id") in valid_ids
        }
    return [(gen_uuid(), k, v) for k, values in data.items() if values is not None for v in values]

if __name__ == "__main__":
    # Define file paths
    data_path = Path(__file__).parents[2]/"data"
    team_path = data_path/DATA_FILES["teams"]
    conference_path = data_path/DATA_FILES["conferences"]
    game_path = data_path/DATA_FILES["games"]
    load_dotenv()
    # Pipeline
    teams = get_json(team_path)
    teams = rename_teams(teams)
    teams, removed_items, team_names = seperate_struct_items(teams)
    conf = get_json(conference_path)
    team_conf, conf = get_all_conference_data(conf)
    # Fbs filter
    fbs_teams = [team for team in teams if team.get("classification") == "FBS"]
    fbs_idx = [i for i, team in enumerate(teams) if team.get("classification") == "FBS"]
    # Locations
    locations = removed_items["location"]
    fbs_team_ids = [team.get("team_id") for team in fbs_teams]
    fbs_locations = [loc for loc in locations if loc.get("team_id") in fbs_team_ids]
    # Extra team data
    alternate_names = repack_team_data(teams, removed_items["alternate_names"], fbs_team_ids)
    logos = repack_team_data(teams, removed_items["logos"], fbs_team_ids)
    alternate_names = [
        {"alternate_name_uuid": gen_uuid(), "team_id": k, "alternate_name": v} 
        for item in alternate_names for _, k, v in [item]
    ]
    logos = [
        {"logo_uuid": gen_uuid(), "team_id": k, "logo_url": v} 
        for item in logos for _, k, v in [item]
    ]
    # FBS conferences
    fbs_team_conf = [item for item in team_conf if item.get("team_id") in fbs_team_ids]
    # Games
    games = get_json(game_path)
    games = [rename_keys(g, GAME_RENAMES) for g in games]
    fbs_games = [item for item in games if item.get("home_team_id") in fbs_team_ids]
    # Engine creation, no metadata set
    engine = create_engine(os.getenv("PG_CONN_CFB"))
    metadata = MetaData()

    class WriteTables:
        def __init__(self, engine, metadata):
            self.engine = engine
            self.metadata = metadata

        def populate_table(self, table_name, data):
            table = Table(table_name, self.metadata, schema="fbs", autoload_with=self.engine)
            with self.engine.begin() as conn:
                conn.execute(insert(table), data)
                print(f"Inserted {len(data)} rows into the {table_name} table.\n")

    writer = WriteTables(engine, metadata)
    writer.populate_table("conferences", conf)
    writer.populate_table("teams", fbs_teams)
    writer.populate_table("team_locations", fbs_locations)
    writer.populate_table("team_alternate_names", alternate_names)
    writer.populate_table("team_logos", logos)
    writer.populate_table("team_conferences", fbs_team_conf)
    writer.populate_table("games", fbs_games)
    print("All tables populated.")


