from pathlib import Path
import sqlite3
from app_config.config import config
import os
from importlib.resources import files
from importlib.resources.abc import Traversable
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
from app_logger import logger

SQL = files("app_storage.db.sql.queries")


def build_normalized_item(memo: dict, item: Traversable, parent_path: Traversable):
    full_path = parent_path.joinpath(item.name)
    if item.is_dir():
        id = str(
            Path(str(parent_path.joinpath(item.name))).relative_to(str(SQL))
        ).replace("\\", "/")
        children = []
        for c in item.iterdir():
            r = build_normalized_item(memo, c, item)
            if r is not None:
                children.append(r)
        if len(children) > 0:
            memo[id] = {
                "id": id,
                "title": item.name,
                "type": "directory",
                "children": children,
            }
            return id
    if item.name.endswith(".sql"):
        sql_name = item.name.replace(".sql", "")
        id = str(
            Path(str(parent_path.joinpath(sql_name))).relative_to(str(SQL))
        ).replace("\\", "/")
        memo[id] = {
            "id": id,
            "type": "sql",
            "title": sql_name,
            "content": "later",
        }
        return id


def build_normalized(resource: Traversable, parent_path: Traversable):
    memo = dict()
    children = []
    for item in resource.iterdir():
        r = build_normalized_item(memo, item, parent_path)
        if r is not None:
            children.append(r)
    memo["root"] = {
        "id": "/",
        "type": "directory",
        "children": children,
        "title": "/",
    }
    return memo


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
        fetch_with: SqlFetchWith,
    ):
        try:
            factory = None
            if fetch_with == True:
                factory = dict_factory
            elif callable(fetch_with):
                factory = fetch_with
            if factory:
                cursor.row_factory = factory
            sql = self.get_sql(name)
            if params is None:
                cursor.execute(sql)
                if factory:
                    return cursor.fetchall()
            else:
                if factory:
                    results = []
                    for row in params:
                        cursor.execute(sql, row)
                        results.extend(cursor.fetchall())
                    return results
                else:
                    cursor.executemany(sql, params)
        except Exception as e:
            logger.error(
                "Server response",
                extra={
                    "name": name,
                    "sql": sql,
                    "error": e,
                },
            )
            raise

    def execute_one(
        self,
        name: SqlName,
        params__static: SqlParamsStatic | None,
        fetch_with: SqlFetchWith,
    ):
        cursor = self.connection.cursor()
        try:
            cursor.execute("BEGIN")
            result = self.__execute_one(
                cursor,
                name,
                params__static,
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
                    self.__execute_one(cursor, name, params, fetch_with)
                )
            cursor.execute("COMMIT")
        except Exception:
            if self.connection.in_transaction:
                logger.critical(
                    "Rolling back transaction",
                    extra={
                        "params": params,
                        "response": response,
                    },
                )
                cursor.execute("ROLLBACK")
            raise
        finally:
            cursor.close()
        return response

    def get_sql(self, name: str) -> str:
        return self._get_sql_with_filename(self._make_sql_filename(name))

    def _make_sql_filename(self, name: str):
        return f"{name}.sql"

    def _get_sql_with_filename(self, filename: str) -> str:
        return SQL.joinpath(filename).read_text()

    def get_queries(self):
        tree = build_normalized(SQL, SQL)
        return tree
