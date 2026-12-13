from pathlib import Path
import sqlite3
from dataclasses import dataclass
from app_config.config import config, AppConfig
from app_types.storage import JSONValue
from dataclasses import asdict
import os


@dataclass
class DummyResult:
    id: int
    message: str

    def to_dict(self) -> JSONValue:
        return asdict(self)


def dummy_factory(cursor: sqlite3.Cursor, row: tuple) -> DummyResult:
    fields = [column[0] for column in cursor.description]
    return DummyResult(**dict(zip(fields, row)))


class Storage:
    path: Path
    db: str

    def __init__(self, config: AppConfig) -> None:
        self.path = config.get_storage_path()
        self.db = config.get_sql_db_basename()

    def do_dummy(self) -> list[DummyResult]:
        db_file = self.path / self.db

        if db_file.is_file():
            os.remove(db_file)

        with sqlite3.connect(db_file) as conn:
            conn.row_factory = dummy_factory
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE dummy (
                    id INT
                    , message INT
                );
            """)
            cursor.executemany(
                "INSERT INTO dummy (id, message) VALUES (:id, :message)",
                [
                    {"id": 1, "message": "hello"},
                    {"id": 2, "message": "hi"},
                ],
            )
            cursor.execute("SELECT * FROM dummy")
            return cursor.fetchall()


storage = Storage(config)
