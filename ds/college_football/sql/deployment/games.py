import pandas as pd
from pathlib import Path
import os
import psycopg

CONN_ARGS = {
    'host':os.getenv("PGHOST"),
    'port':os.getenv("PGPORT"),
    'dbname':os.getenv("CFB_DB"),
    'user':os.getenv("PGUSER"),
    'password':os.getenv("PGPASSWORD"),}

conn = psycopg.connect(**CONN_ARGS)
data_path = Path.cwd().parents[0]/"data"/"processed"
games = pd.read_csv(data_path/"games_2026.csv")
teams = pd.read_csv(data_path/"fbs_teams.csv")
team_ids = list(teams['team_id'])

# Assign Week
games["date"] = pd.to_datetime(games["date"], utc=True, format='ISO8601')
regular = games[games["season_type"] == 2].copy()
first_saturday = (
    regular
    .assign(date_only=regular["date"].dt.normalize())
    .loc[lambda x: x["date_only"].dt.dayofweek == 5]
    .groupby("season")["date_only"]
    .min()
)
games["week"] = pd.NA
mask = games["season_type"] == 2
games.loc[mask, "week"] = (
    (
        games.loc[mask, "date"].dt.normalize()
        - games.loc[mask, "season"].map(first_saturday)
    ).dt.days // 7
)

# Sort columns
games_db = games[[
    "season", "event_id", "date", "season_type", "week", 
    "home_team_id", "away_team_id", "home_score", "away_score", "status", 
    "venue", "neutral_site", "source",
    ]].copy()
games_db = games_db.rename(columns={"season":"season_year","date":"game_date"})
games_db = games_db[(games_db['away_team_id'].isin(team_ids))&(games_db['home_team_id'].isin(team_ids))]

# parameterized SQL
sql = """
INSERT INTO fbs.games (
    season_year, event_id, game_date, season_type, week, 
    home_team_id, away_team_id, home_score, away_score, status, 
    venue, neutral_site, source
    )
VALUES (%s, %s,%s, %s,%s, %s,%s, %s,%s, %s,%s, %s,%s);
"""
rows = list(games_db.itertuples(index=False, name=None))
print(rows[:3])

with conn.cursor() as cur:
    cur.executemany(sql, rows)
conn.commit() 