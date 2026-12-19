import uuid, json, os
from pathlib import Path
from processing_constants import RENAMES, DATA_FILES
from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.dialects.postgresql import insert

""" This module assumes input data is in json form in the data sub-directory"""


TEAM_RENAMES = RENAMES["TEAM_RENAMES"]
LOC_RENAMES = RENAMES["LOC_RENAMES"]
CONF_RENAMES = RENAMES["CONF_RENAMES"]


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
        team["classification"] = team.get("classification").upper() if team.get("classification") else None
    return [team for team in teams if team.get('classification') is not None]

def seperate_struct_items(data: list) -> list:
    # items to remove
    removed_items = {"location": [], "logos": [], "alt_names": []}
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

def process_conference(data: dict) -> dict:
    for item in ["team_id", "team", "start_year", "end_year"]:
        if item in data:
            data.pop(item, None)
    data["has_divisions"] = False
    if data.get("conferenceDivision") not in ["null", None]:
        data["has_division"] = True
    data.pop("conferenceDivision", None)
    return data

def get_all_conference_data(data: list) -> list:
    data = [rename_keys(item, CONF_RENAMES) for item in data]
    for item in data:
        item["classification"] = item.get("classification").upper() if item.get("classification") else None
    team_data = data.copy()
    data = get_unique_conference_data(data)
    data = [process_conference(item) for item in data]
    return team_data, data


if __name__ == "__main__":
    data_path = Path(__file__).parents[2]/"data"
    team_path = data_path/DATA_FILES["teams"]
    conference_path = data_path/DATA_FILES["conferences"]
    game_path = data_path/DATA_FILES["games"]

    # pipeline
    teams = get_json(team_path)
    teams = rename_teams(teams)
    teams, removed_items, team_names = seperate_struct_items(teams)
    conf = get_json(conference_path)
    team_conf, conf = get_all_conference_data(conf)
    fbs_teams = [team for team in teams if team.get("classification") == "FBS"]
    # locations
    locations = removed_items["location"]
    fbs_team_ids = [team.get("team_id") for team in fbs_teams]
    fbs_locations = [loc for loc in locations if loc.get("team_id") in fbs_team_ids]


    engine = create_engine(os.getenv("PG_CONN_CFB"))
    metadata = MetaData()

class WriteTables:
    def __init__(self, engine, metadata):
        self.engine = engine
        self.metadata = metadata

    def populate_table(self, table_name, data, conn):
        table = Table(table_name, self.metadata, schema="fbs", autoload_with=self.engine)
        with self.engine.begin() as conn:
            conn.execute(insert(table), data)
            print(f"Inserted {len(data)} rows into the {table_name} table.\n")


writer = WriteTables(engine, metadata)
writer.populate_table("conferences", conf)
writer.populate_table("teams", fbs_teams)
writer.populate_table("team_locations", fbs_locations)





    # populate fbs team alternate names
    # populate fbs team logos
    # populate fbs team conferences
    # populate fbs seasons 
    # populate fbs games

