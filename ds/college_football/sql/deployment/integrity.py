import os
import psycopg

CONN_ARGS = {
    'host':os.getenv("PGHOST"),
    'port':os.getenv("PGPORT"),
    'dbname':os.getenv("CFB_DB"),
    'user':os.getenv("PGUSER"),
    'password':os.getenv("PGPASSWORD"),}


conn = psycopg.connect(**CONN_ARGS)
query = f"""
SELECT COUNT(*)
FROM fbs.games;
"""
no_home = f"""
SELECT g.event_id, g.home_team_id
FROM fbs.games g
LEFT JOIN fbs.teams t
    ON g.home_team_id = t.team_id
WHERE t.team_id IS NULL;
"""

no_away = f"""
SELECT g.event_id, g.away_team_id
FROM fbs.games g
LEFT JOIN fbs.teams t
    ON g.away_team_id = t.team_id
WHERE t.team_id IS NULL;
"""

no_season = f"""
SELECT g.event_id, g.season_year
FROM fbs.games g
LEFT JOIN fbs.seasons s
    ON g.season_year = s.season_year
WHERE s.season_year IS NULL;
"""

with conn.cursor() as cur:
    cur.execute(query)
    print(f"Entries: {cur.fetchone()}")

with conn.cursor() as cur:
    cur.execute(no_home)
    print(f"Missing Home Teams: {cur.fetchone()}")

with conn.cursor() as cur:
    cur.execute(no_away)
    print(f"Missing Away Teams: {cur.fetchone()}")

with conn.cursor() as cur:
    cur.execute(no_season)
    print(f"Missing Season: {cur.fetchone()}")