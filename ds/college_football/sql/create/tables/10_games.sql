CREATE TABLE fbs.games (
    event_id INTEGER PRIMARY KEY,

    season_year INTEGER NOT NULL
        REFERENCES fbs.seasons(season_year),

    game_date TIMESTAMPTZ NOT NULL,

    season_type SMALLINT NOT NULL,

    week SMALLINT,

    home_team_id INTEGER NOT NULL
        REFERENCES fbs.teams(team_id),

    away_team_id INTEGER NOT NULL
        REFERENCES fbs.teams(team_id),

    home_score SMALLINT
        CHECK (home_score >= 0),

    away_score SMALLINT
        CHECK (away_score >= 0),

    status TEXT NOT NULL,

    venue TEXT,

    neutral_site BOOLEAN NOT NULL DEFAULT FALSE,

    source TEXT

    CONSTRAINT game_different_teams
        CHECK (home_team_id <> away_team_id)
);