CREATE TABLE fbs.team_conferences (
    team_id             INTEGER NOT NULL REFERENCES fbs.teams(team_id),
    team_name           TEXT NOT NULL REFERENCES fbs.teams(team_name),
    conference_id       INTEGER NOT NULL REFERENCES fbs.conferences(conference_id),
    conference_name     TEXT NOT NULL REFERENCES fbs.conferences(conference_name),
    start_year          INTEGER NOT NULL,
    end_year            INTEGER,
    PRIMARY KEY (team_id, conference_id, start_year)
);

