from pathlib import Path
import sqlite3
from app_config.config import config
import os
from importlib.resources import files
import contextlib
import threading

sql = files("app_storage.sql")


def dict_factory(cursor: sqlite3.Cursor, row: tuple) -> dict:
    fields = [column[0] for column in cursor.description]
    return dict(zip(fields, row))


class Db:
    db_path: Path

    def __init__(self) -> None:
        self.db_path = config.get_db_path()
        os.makedirs(self.db_path.parent, exist_ok=True)
        self.local = threading.local()
        self.create_tables()

    def create_tables(self):
        try:
            self.execute("log/create")
        except:
            pass
        try:
            self.execute("object/create")
        except:
            pass
        try:
            self.execute("image/create")
        except:
            pass

    @property
    def connection(self):
        if not hasattr(self.local, "connection"):
            self.local.connection = sqlite3.connect(self.db_path, isolation_level=None)
        return self.local.connection

    # def execute_cursor(self, cursor, name: str, params: list[dict]):
    #     sql = self.get_sql(name)
    #     param_len = len(params)
    #     if param_len > 1:
    #         cursor.executemany(sql, params)
    #     if param_len == 1:
    #         cursor.execute(sql, params[0])
    #     else:
    #         cursor.execute(sql)

    def execute(self, name: str, params: list[dict] = [], fetch_all_dict: bool = False):
        with self.cursor() as cursor:
            cursor.row_factory = dict_factory
            sql = self.get_sql(name)
            param_len = len(params)
            if param_len > 1:
                cursor.executemany(sql, params)
            if param_len == 1:
                cursor.execute(sql, params[0])
            else:
                cursor.execute(sql)
            if fetch_all_dict:
                return cursor.fetchall()

    def get_sql(self, name: str) -> str:
        return sql.joinpath(f"{name}.sql").read_text()

    def fetch_all_dict(self, name: str):
        with self.cursor(dict_factory) as cursor:
            cursor.execute(self.get_sql(name))
            return cursor.fetchall()

    @contextlib.contextmanager
    def cursor(self, factory=None):
        conn = self.connection
        cursor = conn.cursor()
        if factory:
            cursor.row_factory = factory
        try:
            cursor.execute("BEGIN")
            yield cursor
            cursor.execute("COMMIT")
        except Exception:
            conn.execute("ROLLBACK")
            raise
        finally:
            cursor.close()
