from typing import ParamSpec, TypeVar, Callable, Union
from functools import wraps

P = ParamSpec("P")
T = TypeVar("T")


def only_one(func: Callable[P, Union[list[T], None]]) -> Callable[P, T]:
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        result = func(*args, **kwargs)
        if result is None:
            raise ValueError("Expected a list, got None")
        if len(result) != 1:
            raise ValueError(f"Expected exactly one element, got {len(result)}")
        return result[0]

    return wrapper


def at_least_one(func: Callable[P, Union[list[T], None]]) -> Callable[P, list[T]]:
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> list[T]:
        result = func(*args, **kwargs)
        if result is None:
            raise ValueError("Expected a list, got None")
        if len(result) == 0:
            raise ValueError(f"Expected at least one element")
        return result

    return wrapper


def not_none(func: Callable[P, Union[list[T], None]]) -> Callable[P, list[T]]:
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> list[T]:
        result = func(*args, **kwargs)
        if result is None:
            raise ValueError("Expected a list, got None")
        return result

    return wrapper


def first_elem_of_execute_one(f: Callable[P, Union[list[T], None]]) -> Callable[P, T]:
    def wrapper(*args: P.args, **kwargs: P.kwargs):
        result = f(*args, **kwargs)
        assert result
        result = result[0]
        assert result
        return result

    return wrapper
