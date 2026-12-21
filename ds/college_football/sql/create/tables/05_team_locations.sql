DROP TABLE IF EXISTS fbs.team_locations CASCADE;
CREATE TABLE fbs.team_locations (
    team_id                     INTEGER NOT NULL            -- Reference to the team
        REFERENCES fbs.teams(team_id),                      
    location_id                 INTEGER PRIMARY KEY,        -- Reference to the location
    stadium_name                TEXT NOT NULL,              -- Name of the location
    city                        TEXT NOT NULL,              -- City of the location
    state                       TEXT NOT NULL,              -- State of the location
    zip                         TEXT NOT NULL,              -- Zip code of the location
    country_code                TEXT NOT NULL,              -- Country code of the location
    timezone                    TEXT NOT NULL,              -- Timezone of the location
    latitude                    REAL NOT NULL,              -- Latitude of the location
    longitude                   REAL NOT NULL,              -- Longitude of the location
    elevation_meters            REAL NOT NULL,              -- Elevation of the location in meters
    stadium_capacity            INTEGER NOT NULL,           -- Capacity of the stadium at the location
    stadium_construction_year   INTEGER NOT NULL,           -- Year of construction of the stadium at the location
    has_grass                   BOOLEAN NOT NULL,           -- Indicates if the stadium has a grass field
    has_dome                    BOOLEAN NOT NULL,           -- Indicates if the stadium has a dome
    CONSTRAINT fk_team FOREIGN KEY (team_id) REFERENCES fbs.teams(team_id)
);