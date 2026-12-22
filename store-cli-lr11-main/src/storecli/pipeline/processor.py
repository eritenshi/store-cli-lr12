"""Модуль класса-конвейера CheckoutPipeline."""

import logging
from typing import Callable, Iterable, Iterator

logger = logging.getLogger("storecli")
Operation = Callable[[list[dict]], list[dict]]


class CheckoutPipeline:
    """Класс-конвейер для последовательной обработки товаров с логированием шагов."""

    def __init__(self, operations: Iterable[Operation]) -> None:
        """Инициализирует конвейер списком операций."""
        self._operations: list[Operation] = list(operations)

    def process(self, items: list[dict], verbose: bool = True) -> list[dict]:
        """Применяет все операции последовательно и логирует каждый шаг через DEBUG."""
        current = list(items)
        for step, operation in enumerate(self._operations, start=1):
            current = operation(current)
            if verbose:
                logger.debug(
                    "Шаг %d [%s]: осталось %d товаров",
                    step,
                    operation.__name__,
                    len(current),
                )
        return current

    def __len__(self) -> int:
        """Возвращает количество операций в конвейере."""
        return len(self._operations)

    def __iter__(self) -> Iterator[Operation]:
        """Итерация по самим операциям конвейера."""
        return iter(self._operations)
