import os
import psycopg
from psycopg import sql
import argparse


class Session:

    def __init__(self):

        self.CONN_ARGS = {
            'host':os.getenv("PGHOST"),
            'port':os.getenv("PGPORT"),
            'dbname':os.getenv("CFB_DB"),
            'user':os.getenv("PGUSER"),
            'password':os.getenv("PGPASSWORD"),
            }
        
        self.conn = psycopg.connect(**self.CONN_ARGS)
        self.current_schema = None
        self.current_table = None
        self.conflict_rule = "update"

    def insert_dataframe(self, df, schema=None, table=None, conflict=None):
        if df.empty:
            return 

        self._validate_schema_specification(schema, table, conflict)
        primary_keys = self._get_primary_keys()
        columns = list(df.columns)
        self._validate_update(primary_keys, columns)

        self._last_query = sql.SQL("INSERT INTO {}.{} ({}) VALUES ({})").format(
            sql.Identifier(schema),
            sql.Identifier(table),
            sql.SQL(", ").join(map(sql.Identifier, columns)),
            sql.SQL(", ").join(sql.Placeholder() for _ in columns)
        )
        query = self._add_sql_conflicts(primary_keys)
        with self.conn.cursor() as cur:
            cur.executemany(query, df.itertuples(index=False, name=None))


    def _validate_schema_specification(self, schema, table, conflict):
        if schema is not None:
             self.current_schema = schema
        elif self.current_schema is None:
            raise ValueError("Specify Schema")

        if table is not None:
            self.current_table = table
        elif self.current_table is None:
            raise ValueError("Specify Table")         

        if conflict is not None:
            self.conflict_rule = conflict

    def _get_primary_keys(self):
        pk_query = """
        SELECT a.attname
        FROM pg_index i
        JOIN pg_attribute a
            ON a.attrelid = i.indrelid
            AND a.attnum = ANY(i.indkey)
        WHERE i.indrelid = %s::regclass
            AND i.indisprimary
        ORDER BY array_position(i.indkey, a.attnum);
        """
        with self.conn.cursor() as cur:
            cur.execute(pk_query, (f'"{self.current_schema}"."{self.current_table}"',))
            return [row[0] for row in cur.fetchall()]

    def _validate_update(self, primary_keys, columns):
        if self.conflict_rule == "update" and not primary_keys:
            raise ValueError(f"{self.current_schema}.{self.current_table} has no primary key")
        if self.conflict_rule == "update":
            self._last_update_columns = [col for col in columns if col not in primary_keys]
            if not self._last_update_columns:
                raise ValueError("No non-primary key columns are available to update.")

    def _add_sql_conflicts(self, primary_keys):
        if self.conflict_rule == "ignore":
            self._last_query += sql.SQL(" ON CONFLICT DO NOTHING")
        elif self.conflict_rule == "update":
            self._last_query += sql.SQL(" ON CONFLICT ({}) DO UPDATE SET {}").format(
            sql.SQL(", ").join(map(sql.Identifier, primary_keys)),
            sql.SQL(", ").join(
                sql.SQL("{} = EXCLUDED.{}").format(
                    sql.Identifier(col),
                    sql.Identifier(col)
                )
                for col in self._last_update_columns
            )
        )
        elif self.conflict_rule != "error":
            raise ValueError(f"Unsupported Conflict Policy: self.conflict_rule = {self.conflict_rule}")
        return self._last_query
        

if __name__ == "__main__":
    import pandas as pd 
    db = Session()
    parser = argparse.ArgumentParser(description="Insert table into a database")
    parser.add_argument("--schema", type=str, default="fbs")
    parser.add_argument("--table", type=str, default="conferences")
    parser.add_argument("--file", type=str, default="file.csv")
    parser.add_argument("--conflict", type=str, default="update")
    df = pd.read_csv(parser.file)
    db.insert_dataframe(df, parser.schema, parser.table, parser.conflict)

