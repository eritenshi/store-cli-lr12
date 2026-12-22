# -*- coding: utf-8 -*-
"""Исправленный скрипт для варианта Closure_6 — «Корзина покупок» (ЛР 11, Этап 2)."""

import functools
import logging
from typing import Any, Callable, Dict, List

logger = logging.getLogger("storecli")

Item = Dict[str, Any]
Operation = Callable[[List[Item]], List[Item]]


def create_discount_applier(percent: float) -> Operation:
    """Возвращает операцию, применяющую скидку percent% к цене каждого товара."""

    def discount_applier(items: List[Item]) -> List[Item]:
        result = []
        for item in items:
            new_item = dict(item)
            new_item["price"] = round(item["price"] * (1 - percent / 100), 2)
            result.append(new_item)
        return result

    discount_applier.__name__ = f"discount_applier({percent}%)"
    return discount_applier


def create_category_filter(category: str) -> Operation:
    """Возвращает операцию, оставляющую только товары заданной категории."""
    target = category.strip().lower()

    def category_filter(items: List[Item]) -> List[Item]:
        return [
            dict(item)
            for item in items
            if item.get("category", "").strip().lower() == target
        ]

    category_filter.__name__ = f"category_filter('{category}')"
    return category_filter


def create_tax_calculator(rate: float) -> Operation:
    """Возвращает операцию, прибавляющую налог rate (в долях) к цене каждого товара."""

    def tax_calculator(items: List[Item]) -> List[Item]:
        result = []
        for item in items:
            new_item = dict(item)
            new_item["price"] = round(item["price"] * (1 + rate), 2)
            result.append(new_item)
        return result

    tax_calculator.__name__ = f"tax_calculator(rate={rate})"
    return tax_calculator


def create_pipeline(operations: List[Operation]) -> Operation:
    """Возвращает функцию, применяющую список операций последовательно (слева направо)."""
    ops = list(operations)

    def pipeline(items: List[Item]) -> List[Item]:
        result = items
        for op in ops:
            result = op(result)
        return result

    pipeline.__name__ = "pipeline"
    return pipeline


def log_calls(func: Callable) -> Callable:
    """Декоратор, логирующий вызовы функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        logger.debug("%s(args=%s, kwargs=%s) -> %s", func.__name__, args, kwargs, result)
        return result

    return wrapper


def count_calls(func: Callable) -> Callable:
    """Декоратор, считающий количество вызовов функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    """Декоратор с параметром: повторяет вызов функции до times раз при исключении."""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc
                    logger.warning("Попытка %d/%d не удалась: %s", attempt + 1, times, exc)
            raise last_exception

        return wrapper

    return decorator


class ShoppingCart:
    """Класс-корзина покупок, хранящая список товаров и применяющая к ним операции."""

    def __init__(self, items: List[Item], history: List[str] | None = None):
        self._items = [dict(item) for item in items]
        self._history = list(history) if history is not None else []

    def __call__(self, operation: Callable) -> "ShoppingCart":
        """Применяет операцию к товарам, мутирует объект, обновляет историю."""
        self._items = operation(self._items)
        name = getattr(operation, "__name__", str(operation))
        self._history.append(name)
        return self

    def __len__(self) -> int:
        return len(self._items)

    def __str__(self) -> str:
        if not self._items:
            return "Корзина пуста"
        preview = ", ".join(
            f"{item['name']} ({item['price']} руб.)" for item in self._items[:3]
        )
        extra = f" ... и ещё {len(self._items) - 3}" if len(self._items) > 3 else ""
        return f"Корзина [{len(self)} шт.]: {preview}{extra}"

    def history(self) -> List[str]:
        return list(self._history)

    @property
    def items(self) -> List[Item]:
        return [dict(item) for item in self._items]


class CheckoutPipeline:
    """Класс-конвейер, применяющий список операций к товарам последовательно."""

    def __init__(self, operations: List[Operation]):
        self._operations = list(operations)

    def process(self, items: List[Item]) -> List[Item]:
        """Применяет все операции последовательно с логированием."""
        current = [dict(item) for item in items]
        for op in self._operations:
            name = getattr(op, "__name__", str(op))
            current = op(current)
            logger.debug("[%s] товаров: %d", name, len(current))
        logger.debug("[FINAL] Итоговый результат: %d товаров", len(current))
        return current

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)


ITEMS = [
    {"name": "Ноутбук", "category": "электроника", "price": 1000.0},
    {"name": "Мышка", "category": "электроника", "price": 50.0},
    {"name": "Книга", "category": "канцелярия", "price": 20.0},
    {"name": "Ручка", "category": "канцелярия", "price": 5.0},
    {"name": "Монитор", "category": "электроника", "price": 300.0},
]
