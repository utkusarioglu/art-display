from pathlib import Path
import sqlite3
from app_config.config import config
import os
from importlib.resources import files
import threading
from typing import Union, Callable, Any

SqlFactory = Callable[[sqlite3.Cursor, tuple], dict]

ExecuteManyItem = tuple[
    str,
    Union[list[dict], None],
    Union[bool, SqlFactory, None],
]

SQL = files("app_storage.db.queries")

INIT_SQL: list[ExecuteManyItem] = [
    # ("log/create", None, None),
    ("object/create", None, None),
    ("image/create", None, None),
    ("view/create", None, None),
    ("v2/events/create", None, None),
    ("v2/artists/create", None, None),
    ("v2/sources/create", None, None),
    ("v2/artist_source_assoc/create", None, None),
    ("v2/artist_artist_assoc/create", None, None),
]


def dict_factory(cursor: sqlite3.Cursor, row: tuple) -> dict:
    fields = [column[0] for column in cursor.description]
    return dict(zip(fields, row))


class Sql:
    db_path: Path

    def __init__(self) -> None:
        self.db_path = config.get_db_path()
        os.makedirs(self.db_path.parent, exist_ok=True)
        self.local = threading.local()
        self.create_tables()

    def create_tables(self):
        self.execute_many(INIT_SQL)

    @property
    def connection(self):
        if not hasattr(self.local, "connection"):
            self.local.connection = sqlite3.connect(self.db_path, isolation_level=None)
        return self.local.connection

    def execute_many(self, list: list[ExecuteManyItem]) -> dict[str, list[Any]]:
        response = {}
        assert len(list) > 0, "Execute many list needs to have length"
        cursor = self.connection.cursor()
        try:
            cursor.execute("BEGIN")
            for name, params, fetch_with in list:
                if fetch_with == None:
                    factory = None
                if fetch_with == True:
                    factory = dict_factory
                elif callable(fetch_with):
                    factory = fetch_with
                else:
                    RuntimeError(f"Unrecognized `fetch_with` value: {fetch_with}")
                if factory:
                    cursor.row_factory = factory
                sql = self.get_sql(name)
                if params is None:
                    cursor.execute(sql)
                elif len(params) == 1:
                    cursor.execute(sql, params[0])
                else:
                    cursor.executemany(sql, params)
                if factory:
                    # response.setdefault(name, []).extend(cursor.fetchall())
                    response[name] = cursor.fetchall()
            cursor.execute("COMMIT")
        except Exception:
            if self.connection.in_transaction:
                cursor.execute("ROLLBACK")
            raise
        finally:
            cursor.close()
        return response

    def get_sql(self, name: str) -> str:
        return SQL.joinpath(f"{name}.sql").read_text()

    def fetch_all_dict(self, name: str):
        return self.execute_many([(name, None, True)])[name]
