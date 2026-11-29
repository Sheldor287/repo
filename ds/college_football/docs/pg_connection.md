## PostgreSQL Connection Configuration
---
Python connects to the PostgreSQL server using a connection configuration containing the host, port, database, user, and password.

For the local development database:

```python
import psycopg

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="college_football",
    user="postgres",
    password="YOUR_PASSWORD"
)
```

### Connection Parameters

| Parameter | Description |
|---|---|
| `host` | PostgreSQL server location. `localhost` means the server is running on the local computer. |
| `port` | PostgreSQL network port. The default is `5432`. |
| `dbname` | The PostgreSQL database to connect to. |
| `user` | PostgreSQL role/user used for authentication. |
| `password` | Password associated with the PostgreSQL user. |

The connection determines which database the Python session operates against. For this project, the connection should target the `college_football` database.

The database hierarchy is:

```text
PostgreSQL Server
└── college_football
    └── fbs
        └── teams
```

### Verifying the Connection

After creating a connection, the active database can be verified with:

```python
with conn.cursor() as cur:
    cur.execute("SELECT current_database();")
    print(cur.fetchone())
```

Expected result:

```text
('college_football',)
```

### Credential Security

Database passwords should **not** be committed to source control or stored directly in project source files.

For local development, credentials can later be moved to environment variables or a `.env` file. The `.env` file should be excluded from Git using `.gitignore`.

The connection configuration and the database credentials should therefore be treated as separate concerns:

```text
Connection configuration
    ├── host
    ├── port
    ├── database
    └── user

Credentials
    └── password
```
## Using Environment Variables for PostgreSQL Credentials

Database credentials should not be hard-coded into Python source files. Instead, local development credentials can be stored in a `.env` file and loaded into Python as environment variables.

### Create a `.env` File

Create a `.env` file. Here is an example:

```text
college_football/
├── .env
├── .gitignore
├── sql/
├── src/
└── ...
```

The `.env` file can contain:

```text
PGHOST=localhost
PGPORT=5432
PGDATABASE=college_football
PGUSER=postgres
PGPASSWORD=your_password
```

The `.env` file contains configuration values specific to the local development environment.

### 2. Add `.env` to `.gitignore`

The `.env` file should **not** be committed to Git because it contains credentials.

Add the following to `.gitignore`:

```text
.env
```

This allows the project to use environment-based configuration without exposing the database password in the repository.

### 3. Install `python-dotenv`

The `python-dotenv` package can load values from `.env` into Python's environment:

```python
%pip install python-dotenv
```

Then:

```python
from dotenv import load_dotenv
import os

load_dotenv()
```

Values can now be accessed with:

```python
password = os.getenv("PGPASSWORD")
```

For example:

```python
print(os.getenv("PGDATABASE"))
```

should return:

```text
college_football
```

### 4. Use the Environment Variables for the Connection

The PostgreSQL connection can then be created without putting the password directly into the Python source:

```python
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

conn = psycopg.connect(
    host=os.getenv("PGHOST"),
    port=os.getenv("PGPORT"),
    dbname=os.getenv("PGDATABASE"),
    user=os.getenv("PGUSER"),
    password=os.getenv("PGPASSWORD")
)
```

The resulting configuration flow is:

```text
.env
 │
 │ load_dotenv()
 ▼
Environment Variables
 │
 │ os.getenv()
 ▼
Python
 │
 │ psycopg.connect()
 ▼
PostgreSQL
 │
 └── college_football
```

### 5. Why Use This Approach?

The Python source code can be committed to Git without containing the database password.

For example, the repository contains:

```text
src/database.py
```

but the actual credentials remain in the developer's local environment:

```text
.env
```

Different environments can therefore use different credentials without changing the Python source code.

For example:

```text
Local Development
    PGDATABASE=college_football
    PGUSER=postgres

Test Environment
    PGDATABASE=college_football_test
    PGUSER=test_user

Production
    PGDATABASE=college_football
    PGUSER=application_user
```

The application code can remain unchanged while the environment-specific configuration changes.

### Important

The `.env` file is a **local configuration file**, not a database schema definition. SQL files define the structure of PostgreSQL; environment variables define how Python connects to that PostgreSQL instance.

```text
SQL files
    → database structure

.env
    → connection configuration / credentials

Python
    → application logic and data movement
```