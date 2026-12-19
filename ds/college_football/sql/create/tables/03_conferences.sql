CREATE TABLE fbs.conferences (
    conference_id           INTEGER PRIMARY KEY,
    conference              TEXT NOT NULL,
    conference_short_name   TEXT,
    classification          TEXT,
    has_divisions           BOOLEAN NOT NULL
);