DROP TABLE IF EXISTS fbs.team_logos CASCADE;
CREATE TABLE fbs.team_logos (
    logo_uuid                   UUID PRIMARY KEY,           -- Reference to the logo
    team_id                     INTEGER NOT NULL,           -- Reference to the team
    logo_url                    TEXT NOT NULL,              -- URL of the logo
    CONSTRAINT fk_team FOREIGN KEY (team_id) REFERENCES fbs.teams(team_id)
);