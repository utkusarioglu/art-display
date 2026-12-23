from typing import Union, Callable, Any
import sqlite3

SqlFactory = Callable[[sqlite3.Cursor, tuple], dict]

SqlName = str
SqlParamsOld = Union[list[dict[str, Any]], None]

SqlParamsCb = Callable[[dict], list[dict[str, Any]]]
SqlParams = Union[SqlParamsCb, None]

SqlFetchWith = Union[bool, SqlFactory, None]

ExecuteManyItem = tuple[SqlName, SqlParams, SqlFetchWith]
