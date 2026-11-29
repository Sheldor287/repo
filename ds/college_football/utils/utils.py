import requests
import pandas as pd
from urllib.parse import urlparse
from psycopg import sql


ESPN_FBS_TEAMS_URL = (
    "https://sports.core.api.espn.com/v2/sports/football/leagues/college-football/"
    "seasons/{season}/types/2/groups/80/teams"
)

ESPN_TEAM_URL = (
    "https://sports.core.api.espn.com/v2/sports/football/leagues/college-football/"
    "seasons/{season}/teams/{team_id}"
)

# All-star teams
INVALID_TEAM_IDS = [3193,3146,3145,3197,3194,3144,3198,3147]

def get_fbs_teams(season: int) -> pd.DataFrame:

    session = requests.Session()

    # Get all team references across all pages
    team_refs = []
    first_url = ESPN_FBS_TEAMS_URL.format(season=season)
    response = session.get(first_url, timeout=30)
    response.raise_for_status()
    data = response.json()
    page_count = data.get("pageCount", 1)

    # Iterate over the pages
    for page in range(1, page_count + 1):
        if page == 1:
            page_data = data
        else:
            response = session.get(first_url, params={"page": page}, timeout=30,)
            response.raise_for_status()
            page_data = response.json()
        team_refs.extend(item["$ref"] for item in page_data.get("items", []) if "$ref" in item)

    # Extract team IDs
    team_ids = []
    for ref in team_refs:
        parsed = urlparse(ref)
        path_parts = parsed.path.rstrip("/").split("/")
        team_id = path_parts[-1]
        team_ids.append(int(team_id))
    # Remove duplicates while preserving order
    team_ids = list(dict.fromkeys(team_ids))


    # Get metadata for each team
    teams = []
    for team_id in team_ids:
        url = ESPN_TEAM_URL.format(season=season, team_id=team_id,)
        response = session.get(url, timeout=30)
        response.raise_for_status()
        team_data = response.json()
        teams.append({"team_id": team_id, "team": team_data.get("displayName"),})

    df = pd.DataFrame(teams).sort_values("team").reset_index(drop=True)
    return df[~df['team_id'].isin(INVALID_TEAM_IDS)].reset_index(drop=True)

def insert_dataframe(conn, df, table, schema, conflict="error"):
    if df.empty:
        return
    # Retrieve primary-key columns from PostgreSQL
    pk_query = """
        SELECT a.attname
        FROM pg_index i
        JOIN pg_attribute a
            ON a.attrelid = i.indrelid
            AND a.attnum = ANY(i.indkey)
        WHERE i.indrelid = %s::regclass
            AND i.indisprimary
        ORDER BY array_position(i.indkey, a.attnum);
    """
    # Get Primary Keys
    with conn.cursor() as cur:
        cur.execute(pk_query, (f'"{schema}"."{table}"',))
        primary_keys = [row[0] for row in cur.fetchall()]
    if conflict == "update" and not primary_keys:
        raise ValueError(f"{schema}.{table} has no primary key.")
    columns = list(df.columns)
    if conflict == "update":
        update_columns = [col for col in columns if col not in primary_keys]
        if not update_columns:
            raise ValueError("No non-primary-key columns available to update.")
    # Main INSERT function 
    query = sql.SQL("INSERT INTO {}.{} ({}) VALUES ({})").format(
        sql.Identifier(schema),
        sql.Identifier(table),
        sql.SQL(", ").join(map(sql.Identifier, columns)),
        sql.SQL(", ").join(sql.Placeholder() for _ in columns)
    )
    if conflict == "ignore":
        query += sql.SQL(" ON CONFLICT DO NOTHING")
    elif conflict == "update":
        query += sql.SQL(" ON CONFLICT ({}) DO UPDATE SET {}").format(
            sql.SQL(", ").join(map(sql.Identifier, primary_keys)),
            sql.SQL(", ").join(
                sql.SQL("{} = EXCLUDED.{}").format(
                    sql.Identifier(col),
                    sql.Identifier(col)
                )
                for col in update_columns
            )
        )
    elif conflict != "error":
        raise ValueError(f"Unsupported conflict policy: {conflict}")
    with conn.cursor() as cur:
        cur.executemany(query, df.itertuples(index=False, name=None))
    conn.commit()