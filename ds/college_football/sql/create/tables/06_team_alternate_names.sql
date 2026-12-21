DROP TABLE IF EXISTS fbs.team_alternate_names CASCADE;
CREATE TABLE fbs.team_alternate_names (
    alternate_name_uuid         UUID PRIMARY KEY,           -- Reference to the alternate name
    team_id                     INTEGER NOT NULL,           -- Reference to the team
    alternate_name              TEXT NOT NULL,              -- Alternate name for the team
    CONSTRAINT fk_team FOREIGN KEY (team_id) REFERENCES fbs.teams(team_id)
);