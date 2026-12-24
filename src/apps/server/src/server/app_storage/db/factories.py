import sqlite3
import json


def dict_factory(cursor: sqlite3.Cursor, row: tuple) -> dict:
    fields = [column[0] for column in cursor.description]
    sanitized = [json.loads(r) if isinstance(r, bytes) else r for r in row]
    return dict(zip(fields, sanitized))
