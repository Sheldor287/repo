CREATE TABLE fbs.team_alternate_names (
    alternate_name_id           INTEGER PRIMARY KEY,        -- Reference to the alternate name
    team_id                     INTEGER NOT NULL,           -- Reference to the team
    team_name                   TEXT NOT NULL,              -- Name of the team
    alternate_name              TEXT NOT NULL,              -- Alternate name for the team
    CONSTRAINT fk_team FOREIGN KEY (team_id) REFERENCES fbs.teams(team_id),
    CONSTRAINT fk_teamname FOREIGN KEY (team_name) REFERENCES fbs.teams(team_name)
);