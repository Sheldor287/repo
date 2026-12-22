CREATE TABLE IF NOT EXISTS fbs.plays (
    play_id                 BIGINT PRIMARY KEY,
    drive_id                BIGINT,
    game_id                 BIGINT REFERENCES fbs.games(game_id),
    drive_number            BIGINT,
    play_number             BIGINT,

    offense                 VARCHAR(63),
    offense_score           INTEGER,
    offense_timeouts        SMALLINT,
    defense                 VARCHAR(63),
    defense_score           INTEGER,
    defense_timeouts        SMALLINT,

    period                  SMALLINT,
    clock_minutes           SMALLINT,
    clock_seconds           SMALLINT,
    down                    SMALLINT,
    distance                SMALLINT,
    yardline                SMALLINT,
    yards_to_goal            SMALLINT,
    yards_gained            SMALLINT,
    scoring                 BOOLEAN,
    play_type               VARCHAR(31),
    play_text               TEXT,
    wallclock               TIMESTAMP,
    ppa                     FLOAT
);
/*
ALTER TABLE fbs.plays
RENAME COLUMN yard_to_goal TO yards_to_goal; 
 */
 
 /*
Original JSON structure:

    (Alabama, week 1, 2024)
    "id": "401628319101849902",
    "driveId": "4016283191",
    "gameId": 401628319,
    "driveNumber": 1,
    "playNumber": 1,
    "offense": "Alabama",
    "offenseConference": "SEC",
    "offenseScore": 0,
    "defense": "Western Kentucky",
    "home": "Alabama",
    "away": "Western Kentucky",
    "defenseConference": "Conference USA",
    "defenseScore": 0,
    "period": 1,
    "clock": {
        "seconds": 0,
        "minutes": 15
    },
    "offenseTimeouts": 3,
    "defenseTimeouts": 3,
    "yardline": 35,
    "yardsToGoal": 65,
    "down": 1,
    "distance": 10,
    "yardsGained": 0,
    "scoring": false,
    "playType": "Kickoff",
    "playText": "Conor Talty kickoff for 63 yds for a touchback",
    "wallclock": "2024-08-31T23:11:51.000Z",
    "ppa": null

*/