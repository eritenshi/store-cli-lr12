"""Модуль декораторов для функций обработки заказов и товаров."""

import functools
import logging
from typing import Any, Callable

logger = logging.getLogger("storecli")


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор, логирующий вызовы функции через logger.debug()."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        args_str = ", ".join(repr(a) for a in args)
        kwargs_str = ", ".join(f"{k}={v!r}" for k, v in kwargs.items())
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))

        logger.debug("-> Вызов %s(%s)", func.__name__, all_args)
        result = func(*args, **kwargs)
        if isinstance(result, dict) and "name" in result and "total_batch_price" in result:
            logger.debug(
                "<- Возврат из %s: %s (итого %.2f руб.)",
                func.__name__,
                result["name"],
                result["total_batch_price"],
            )
        else:
            count_info = f"{len(result)} шт." if isinstance(result, list) else repr(result)
            logger.debug("<- Возврат из %s: %s", func.__name__, count_info)
        return result

    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор, считающий количество вызовов через атрибут call_count."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Декоратор с параметром: повторяет вызов функции до times раз при исключении."""

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception: Exception | None = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc
                    logger.warning(
                        "[RETRY] Попытка %d/%d для '%s' не удалась: %s",
                        attempt,
                        times,
                        func.__name__,
                        exc,
                    )
            assert last_exception is not None
            raise last_exception

        return wrapper

    return decorator
