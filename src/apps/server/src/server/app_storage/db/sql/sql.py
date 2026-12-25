from pathlib import Path
import sqlite3
from app_config.config import config
import os
from importlib.resources import files
import threading
from typing import Any
from app_storage.db.types import (
    ExecuteManyItem,
    SqlFetchWith,
    SqlParams,
    SqlName,
    SqlParamsStatic,
)
from app_storage.db.factories import dict_factory

SQL = files("app_storage.db.sql.queries")


class Sql:
    db_path: Path

    def __init__(self) -> None:
        self.db_path = config.get_db_path()
        os.makedirs(self.db_path.parent, exist_ok=True)
        self.local = threading.local()

    @property
    def connection(self):
        if not hasattr(self.local, "connection"):
            self.local.connection = sqlite3.connect(self.db_path, isolation_level=None)
        return self.local.connection

    def __execute_one(
        self,
        cursor: sqlite3.Cursor,
        name: SqlName,
        params: SqlParamsStatic | None,
        # params_cb: SqlParams,
        # params_context: dict,
        fetch_with: SqlFetchWith,
    ):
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
        # if params_cb is None:
        #     cursor.execute(sql)
        # else:
        #     params = params_cb(params_context)
        #     if len(params) == 1:
        #         cursor.execute(sql, params[0])
        #     else:
        #         cursor.executemany(sql, params)
        if params is None:
            cursor.execute(sql)
        else:
            # params = params_cb(params_context)
            if len(params) == 1:
                cursor.execute(sql, params[0])
            else:
                cursor.executemany(sql, params)
        if factory:
            return cursor.fetchall()

    def execute_one(
        self,
        name: SqlName,
        params__static: SqlParamsStatic | None,
        fetch_with: SqlFetchWith,
    ):
        cursor = self.connection.cursor()
        # params_cb = None if params__static is None else lambda _: params__static
        try:
            cursor.execute("BEGIN")
            result = self.__execute_one(
                cursor,
                name,
                params__static,
                # params_cb,
                # {},
                fetch_with,
            )
            cursor.execute("COMMIT")
            return result
        except Exception:
            if self.connection.in_transaction:
                cursor.execute("ROLLBACK")
            raise
        finally:
            cursor.close()

    def execute_many(self, list: list[ExecuteManyItem]) -> dict[str, list[Any]]:
        response = {}
        assert len(list) > 0, "Execute many list needs to have length"
        cursor = self.connection.cursor()
        try:
            cursor.execute("BEGIN")
            for name, params_cb, fetch_with in list:
                response.setdefault(name, [])
                if params_cb is None:
                    params = None
                else:
                    params = params_cb(response)
                response[name].append(
                    self.__execute_one(
                        cursor,
                        name,
                        params,
                        # params_cb,
                        # response,
                        fetch_with,
                    )
                )
            cursor.execute("COMMIT")
        except Exception:
            if self.connection.in_transaction:
                print("ROLLING BACK TRANSACTION\n", params, "\n", response)
                cursor.execute("ROLLBACK")
            raise
        finally:
            cursor.close()
        return response

    def get_sql(self, name: str) -> str:
        return SQL.joinpath(f"{name}.sql").read_text()
