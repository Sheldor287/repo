DROP TABLE IF EXISTS fbs.teams CASCADE;
CREATE TABLE fbs.teams (
    team_id             INTEGER PRIMARY KEY,    -- Primary Key, uniquely identifies each team
    team_name           TEXT NOT NULL,          -- Name of the team
    mascot              TEXT,                   -- Mascot of the team
    abbreviation        TEXT NOT NULL,          -- Team short name
    conference          TEXT,                   -- Conference the team belongs to
    division            TEXT,                   -- Division within the conference (e.g., East, West)
    classification      TEXT NOT NULL,          -- The division of the team (FBS, FCS, ...)
    color               VARCHAR(7),             -- Team color in hex format (e.g., #FFFFFF)
    alternate_color     VARCHAR(7),             -- Alternate team color in hex format (e.g., #FFFFFF)
    twitter_handle      TEXT                    -- Team twitter handle
);

