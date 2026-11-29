CREATE TABLE fbs.team_conferences (
    season_year INTEGER NOT NULL
        REFERENCES fbs.seasons(season_year),

    team_id INTEGER NOT NULL
        REFERENCES fbs.teams(team_id),

    conference_id INTEGER NOT NULL
        REFERENCES fbs.conferences(conference_id),

    PRIMARY KEY (season_year, team_id)
);