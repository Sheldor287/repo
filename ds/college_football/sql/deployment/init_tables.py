from pathlib import Path
from sqlalchemy import create_engine, MetaData, text
from dotenv import load_dotenv
import os

class TableInitializer:
    def __init__(self, engine, metadata, schema=None):
        self.engine = engine
        self.metadata = metadata
        self.schema = schema
        self.files = []

    def add_file_path(self, file_name):
        file_path = Path(file_name)
        if file_path.suffix.lower() != ".sql":
            raise ValueError(f"Expected a SQL file: {file_name}")
        self.files.append(file_path)
        self.files.sort(key=self._get_file_sequence)

    @staticmethod
    def _get_file_sequence(file_path):
        """Extract the numeric sequence from a SQL filename."""
        import re
        match = re.search(r"(\d+)", file_path.stem)
        if not match:
            raise ValueError(
                f"No sequence number found in filename: {file_path.name}"
            )
        return int(match.group(1))

    def reset_files(self):
        self.files.clear()

    def get_next_file(self):
        if self.files:
            return self.files.pop(0)
        return None

    def initialize_table(self):
        sql_file = self.get_next_file()
        if sql_file is None:
            return
        sql_script = sql_file.read_text(encoding="utf-8")

        with self.engine.begin() as conn:
            conn.execute(text(sql_script))

    def initialize_all_tables(self):
        while self.files:
            self.initialize_table()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Initialize database tables from SQL files.")
    parser.add_argument("--dir", type=Path, help="Directory containing SQL files.")
    args = parser.parse_args()
    load_dotenv()
    engine = create_engine(os.getenv("PG_CONN_CFB"))
    metadata = MetaData()

    cwd = Path.cwd()
    dir_path = args.dir if args.dir else cwd.parent/"create"/"tables"
    table_initializer = TableInitializer(engine, metadata)
    for file_path in dir_path.glob("*.sql"):
        table_initializer.add_file_path(file_path)
    table_initializer.initialize_all_tables()


