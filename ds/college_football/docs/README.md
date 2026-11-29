# Using PostgreSQL in Python 
---
## 1. Mental Model:

**Database:** A continer for data -- *college_football* 
**Schema:** A namespace inside the database -- *fbs*
**Table:** A structured collection -- *fbs.teams*
**Row:** One observation within a table -- 001 Georgia Bulldogs

### Using PGAdmin:

``` CREATE DATABASE college_football;```
within the new database:
``` CREATE SCHEMA fbs;```

### Using SQL Files:

A .sql file itself does not belong to a database. The database is determined by the connection/session that executes the file.
- SQL file --> PG Server --> database

### Python vs SQL:

- **SQL:** What does my database look like?
- **Scripting Language:** How does my data get there?

## 2. Implimentation in Python:

For PostgreSQL, the python driver is ```psycopg```:

``` %pip install psycopg[binary] ``` or ``` conda install psycopg[binary] ```


### PostgreSQL UI vs Python:
#### PostgreSQL
PostgreSQL has a UI or data-side data loading can be used:

```
COPY fbs.teams (team_id, team)
FROM 'path/to/teams.csv'
WITH (FORMAT csv, HEADER true);
```
#### Python
Python can directly use SQL's COPY framework through `conn.cursor()`. *Python can be used for validation and uploading side by side.* 

## 3. Entering Data

```
IF no record:
    INSERT
ELSE (existing record):
    POLICY
```

`POLICY 1: FAIL`Roll back database   
This should be used when the duplicate or conflict represents something that shouldn't happen.
`POLICY 2: INGORE`Log and continue
Sometimes the incoming record is simply already present and that's completely acceptable.
`POLICY 3: UPDATE`Log and continue
When useful data differs from current information.

**Example Log:**
```
timestamp              team_id    action     details
2026-11-29 11:02:15    2005       INSERT     new team
2026-11-29 11:02:15    333        IGNORE     already exists
2026-11-29 11:02:16    57         UPDATE     team name changed
```
### Concepts:

#### IGNORE:

```
INSERT INTO fbs.teams (team_id, team)
VALUES (%s, %s)
ON CONFLICT (team_id) DO NOTHING;
```

#### UPDATE:

```
INSERT INTO fbs.teams (team_id, team)
VALUES (%s, %s)
ON CONFLICT (team_id)
DO UPDATE SET
    team = EXCLUDED.team;
```

#### FAIL (Python):
```
run_a_failed_import = True
if run_a_failed_import:
    with conn.cursor() as cur:
        cur.executemany(sql, rows)
    conn.commit()
    conn.rollback() # Discard failed transaction
    # and return the connection to a usable state
```

#### Conditions:
| Condition | Policy | Result |
|---|---|---|
| New team | `insert` | `INSERT` |
| Existing, same data | `ignore` | `IGNORE` + log |
| Existing, changed data | `update` | `UPDATE` + log |
| Existing, same data | `fail` | `FAIL` + rollback |
| Existing, changed data | `fail` | `FAIL` + rollback |

### Transactions:
A transaction is a group of database operations that PostgreSQL treats as one unit of work. ***Either all of the changes are made, or none are.*** Without a transaction boundary: 

```
Without a boundary:         With a boundary:
INSERT team A | saved       INSERT team A 
INSERT team B | saved  -->  INSERT team B         --> triggers roll-back
INSERT team C | failed      INSERT team C (fails)
```

#### In PGAdmin:

```
BEGIN;
```
```
UPDATE fbs.teams
SET team = 'TEST TEAM A'
WHERE team_id = 2005;
```
```
SELECT team_id, team
FROM fbs.teams
WHERE team_id = 2005;
```
**Result:**
`2005 | TEST TEAM A`

Valid SQL, followed by error:
```
UPDATE fbs.teams
SET team = 'TEST TEAM B'
WHERE team_id = 2006;

INSERT INTO fbs.teams (team_id, team)
VALUES (2005, 'THIS SHOULD FAIL');
```
**LOG:**
```
2026-11-29 12:35:11 [ INFO] Executing: SELECT team_id
 FROM fbs.teams
 LIMIT 1
2026-11-29 12:35:11 [ INFO] Result: 1 rows retrieved in 3ms
2026-11-29 12:35:32 [ INFO] Executing: INSERT INTO fbs.teams (team_id, team)
 VALUES (2005, 'THIS SHOULD FAIL')
2026-11-29 12:35:32 [ERROR] duplicate key value violates unique constraint "teams_pkey"
2026-11-29 12:35:49 [ INFO] Executing: ROLLBACK
2026-11-29 12:35:49 [ INFO] there is no transaction in progress
2026-11-29 12:35:49 [ INFO] Result: Completed in 2ms
```
### Savepoints:

We want to minimize rollbacks. Therefore we introduce savepoints:

```
BEGIN
    operation A
    operation B

    SAVEPOINT sp1

    operation C  ← fails

    ROLLBACK TO sp1

    operation D
COMMIT
```

This is a natural way to implement ingestion policy because then it can look like:

```
Transaction 
|
Record 1 --> INSERT
Record 2 --> INGORE
Record 3 --> UPDATE
Record 4 --> ERROR --> ROLLBACK TO SAVEPOINT
Record 5 --> INSERT
|
COMMIT
```
The transaction controls persistence. The ingestion log records what happened.
`ROLLBACK` = No transaction 
`ROLLBACK TO SAVEPOINT sp1` = Keep the transaction alive