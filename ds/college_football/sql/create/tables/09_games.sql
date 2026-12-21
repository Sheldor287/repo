DROP TABLE IF EXISTS fbs.games CASCADE;
CREATE TABLE fbs.games (
    -- Game Information
    game_id                     INTEGER PRIMARY KEY,
    season                      INTEGER NOT NULL,
    week                        SMALLINT,
    season_type                 TEXT NOT NULL,
    start_date                  TIMESTAMPTZ NOT NULL,
    start_time_tbd              BOOLEAN NOT NULL DEFAULT FALSE,
    completed                   BOOLEAN NOT NULL DEFAULT TRUE,
    neutral_site                BOOLEAN NOT NULL DEFAULT FALSE,
    conference_game             BOOLEAN NOT NULL DEFAULT FALSE,
    location_id                 INTEGER NOT NULL CONSTRAINT location_id_check CHECK (neutral_site = TRUE OR location_id IS NOT NULL),
    stadium_name                TEXT,

    -- Home Team Information
    home_team_id                INTEGER NOT NULL REFERENCES fbs.teams(team_id),
    home_team_name              TEXT,
    home_conference             TEXT,
    home_classification         TEXT,
    home_score                  SMALLINT CHECK (home_score >= 0),
    home_scoreline              SMALLINT[]
        CHECK (ARRAY_LENGTH(home_scoreline, 1) >= 4),
    home_win_probability        FLOAT
        CHECK (home_win_probability BETWEEN 0 AND 1),
    home_pregame_elo            INTEGER,
    home_postgame_elo           INTEGER,

    -- Away Team Information
    away_team_id                INTEGER NOT NULL,
    away_team_name              TEXT,
    away_conference             TEXT,
    away_classification         TEXT,
    away_score                  SMALLINT CHECK (away_score >= 0),
    away_scoreline              SMALLINT[]
        CHECK (ARRAY_LENGTH(away_scoreline, 1) >= 4),
    away_win_probability        FLOAT
        CHECK (away_win_probability BETWEEN 0 AND 1),
    away_pregame_elo            INTEGER,
    away_postgame_elo           INTEGER,

    -- Additional Game Information
    excitement_index            FLOAT,
    highlights                  TEXT,
    attendance                  INTEGER,
    notes                       TEXT,
    playoff_game                TEXT,

    CONSTRAINT game_different_teams
        CHECK (home_team_id <> away_team_id)
);