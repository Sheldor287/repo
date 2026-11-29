/*
UPDATE fbs.teams
SET team = 'TEST A'
WHERE team_id = 2005;

SAVEPOINT team_change;

UPDATE fbs.teams
SET team = 'TEST B'
WHERE team_id = 2006;

SELECT team_id, team
FROM fbs.teams
WHERE team_id IN (2005, 2006);

    2005 | TEST A
    2006 | TEST B

ROLLBACK TO SAVEPOINT team_change;

SELECT team_id, team
FROM fbs.teams
WHERE team_id IN (2005, 2006);

    2005 | TEST A
    2006 | Akron
*/