from typing import Union, Callable, Any
import sqlite3

SqlFactory = Callable[[sqlite3.Cursor, tuple], dict]

SqlName = str
SqlParamsStatic = list[dict[str, Any]]


SqlParamsCb = Callable[[dict], list[dict[str, Any]]]
SqlParams = Union[SqlParamsCb, None]

SqlFetchWith = Union[bool, SqlFactory, None]

ExecuteManyItem = tuple[SqlName, SqlParams, SqlFetchWith]
