import os
from pathlib import Path
from dotenv import load_dotenv

from cfbd.api.plays_api import PlaysApi
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import create_engine, text, Table, MetaData

from processing_constants import RENAMES
from utils import setup_logger, select_distinct, select_weeks, set_client

PLAY_RENAMES = RENAMES.get("PLAY_RENAMES", {})
PLAY_REMOVES = RENAMES.get("PLAY_REMOVES", [])


def rename_plays(data, renames, removes):
    for key in removes:
        data.pop(key, None)
    for old_key, new_key in renames.items():
        if old_key in data:
            data[new_key] = data.pop(old_key)
    clock = data.pop("clock", None) or {}
    data["clock_minutes"] = clock.get("minutes")
    data["clock_seconds"] = clock.get("seconds")
    return data

def load_plays(plays_table, engine, plays, logger, batch_size=500):
    records = [
        rename_plays(play.to_dict(), PLAY_RENAMES, PLAY_REMOVES)
        for play in plays
    ]
    total = len(records)
    with engine.begin() as conn:
        for start in range(0, total, batch_size):
            batch = records[start:start + batch_size]
            stmt = insert(plays_table).values(batch)
            stmt = stmt.on_conflict_do_update(
                index_elements=[plays_table.c.play_id],
                set_={
                    col.name: stmt.excluded[col.name]
                    for col in plays_table.columns
                    if col.name != "play_id"
                }
            )
            conn.execute(stmt)
            logger.info(
                "Inserted/updated %s / %s", min(start + batch_size, total),total
            )

    return total

def initialize_tables(engine, file_path, logger):
    with open(file_path, "r") as f:
        ddl = f.read()
    with engine.begin() as conn:
        conn.execute(text(ddl))
    logger.info("Initialized table from %s", file_path)
    metadata = MetaData()
    plays_table = Table("plays", metadata, schema="fbs", autoload_with=engine)
    return plays_table

def retrieve_plays(plays_api, year, week):
    return plays_api.get_plays(
        year=year,week=week,classification="fbs",season_type="both"
        )

def process_plays(plays_api,years,plays_table,engine,logger,batch_size=500):
    total_processed = 0
    total_requests = 0
    completed = 0
    empty = 0
    failed = 0
    # Iterate over each year and week
    for year in years:
        weeks = select_weeks(engine, year)
        year_requests = len(weeks)
        total_requests += year_requests
        logger.info("Starting season %s | %s requests", year, year_requests)
        for week in weeks:
            try:
                plays = retrieve_plays(plays_api,year,week)
                if not plays:
                    empty += 1
                    completed += 1
                    logger.info("No plays found | %s | Week %s", year, week)
                    continue
                count = load_plays(plays_table,engine,plays,logger,batch_size)
                total_processed += count
                completed += 1
                logger.info(
                    "Completed | %s | Week %s | %s plays | %s/%s requests",
                    year,week,count,completed,total_requests
                )
            except Exception:
                failed += 1
                logger.exception("Failed | %s | Week %s", year, week)
    logger.info(
        "INGESTION SUMMARY | Processed: %s | "
        "Completed: %s | Empty: %s | Failed: %s",
        total_processed,completed,empty,failed
    )
    return total_processed


if __name__ == "__main__":
    # Initialize engine, api, and table initialization path
    load_dotenv()
    engine = create_engine(os.getenv("PG_CONN_CFB"))
    api_client = set_client()
    plays_api = PlaysApi(api_client)
    logger = setup_logger()
    path = Path(__file__).parents[1]/"create"/"tables"/"10_plays.sql"
    plays_table = initialize_tables(engine, path, logger)
    # Retrieve set to query from existing tables
    years=[2026]
    try:
        record_count = process_plays(plays_api, years, plays_table, engine, logger)
    except Exception as e:
        logger.exception("INGESTION TERMINATED: %s", e)
    finally:
        api_client.close()
        engine.dispose()
        logger.info("CFBD PLAY INGESTION FINISHED")

