DROP TABLE IF EXISTS fbs.conferences CASCADE;
CREATE TABLE fbs.conferences (
    conference_id           INTEGER PRIMARY KEY,
    conference              TEXT,
    conference_short_name   TEXT,
    classification          TEXT,
    has_divisions           BOOLEAN
);