CREATE TABLE fbs.team_logos (
    logo_id                     INTEGER PRIMARY KEY,        -- Reference to the logo
    team_id                     INTEGER NOT NULL,           -- Reference to the team
    team_name                   TEXT NOT NULL,              -- Name of the team
    logo_url                    TEXT NOT NULL,              -- URL of the logo
    CONSTRAINT fk_team FOREIGN KEY (team_id) REFERENCES fbs.teams(team_id),
    CONSTRAINT fk_teamname FOREIGN KEY (team_name) REFERENCES fbs.teams(team_name)
);