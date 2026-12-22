# store-cli (ЛР № 12)

CLI-инструмент для обработки каталога товаров (`list[dict]`), расчёта скидок, налогов и анализа корзины на базе пакета `storecli` (вариант `Closure_6`).

## Вариант и предметная область

* **Вариант ЛР № 8–12:** `Closure_6` (студенты № 6 / № 12)
* **Предметная область:** Товары / корзина интернет-магазина (`list[dict]`)
* **Обоснование формата входных данных:** Выбран формат `.json`, так как каждый товар представляет собой структурированную запись с несколькими разнотипными полями (`name`, `category`, `price`).

## Структура проекта

```text
store-cli-lr12/
├── README.md
├── REPORT_DEBUGGING.md
├── REPORT_PROFILING.md
├── REPORT_COVERAGE.md
├── LICENSE
├── requirements.txt
├── conftest.py
├── .gitignore
├── main.py
├── buggy_closure_6.py
├── data/
│   ├── input.json
│   ├── output.json        # игнорируется Git
│   └── app.log            # игнорируется Git
├── src/
│   └── storecli/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_decorators.py
    ├── test_analyzers.py
    ├── test_pipeline.py
    └── test_edge_cases.py
```


## Установка и запуск

Требуется Python 3.10+ и зависимости из requirements.txt (pytest>=7.0, coverage>=7.0).
```
bash
git clone https://github.com/eritenshi/store-cli-lr12
cd store-cli-lr12
pip install -r requirements.txt
```

## Примеры запуска

1. Просмотр справки по всем аргументам:

    python main.py --help

2. Обработка каталога в режиме конвейера (`process`) с фильтрацией по категории, скидкой 10%, налогом 20% и подробным выводом (`-v`):

    python main.py -i data/input.json -o data/output.json --mode process --category "Электроника" --discount 10 --tax 0.20 -v

3. Анализ корзины (`analyze`) с просмотром истории применённых операций:

    python main.py -i data/input.json --mode analyze --category "Электроника" --discount 15

4. Вывод сводной статистики по каталогу (`stats` — количество позиций, общая стоимость, средняя цена, диапазон цен и уникальные категории):

    python main.py -i data/input.json --mode stats

## Формат входного файла

Входной файл `data/input.json` содержит JSON-массив объектов товаров:

    [
      {"name": "Компьютер", "category": "Электроника", "price": 90000},
      {"name": "Мышка", "category": "Электроника", "price": 3000},
      {"name": "Кофемашина", "category": "Техника", "price": 25000}
    ]

## Таблица аргументов CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию | Назначение |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `--input` | `-i` | `str` | Да | — | Путь к входному JSON-файлу |
| `--output` | `-o` | `str` | Нет | `data/output.json` | Путь к выходному JSON-файлу |
| `--mode` | `-m` | `str` | Нет | `process` | Режим работы (`process`, `analyze`, `stats`) |
| `--verbose` | `-v` | флаг | Нет | `False` | Подробный вывод шагов и декораторов |
| `--category` | — | `str` | Нет | `None` | Фильтрация товаров по категории |
| `--discount` | — | `float` | Нет | `None` | Скидка на товары в процентах |
| `--tax` | — | `float` | Нет | `None` | Налоговая ставка в долях (например, `0.20`) |
| `--help` | `-h` | — | Нет | — | Вывод справки по использованию |

## Тестирование

Модульные тесты написаны с использованием фреймворка `pytest` (фикстуры `@pytest.fixture`, параметризация `@pytest.mark.parametrize`, проверка исключений `pytest.raises`) и расположены в директории `tests/`:

- `tests/test_factories.py` — тесты фабрик преобразователей и конвейера;
- `tests/test_decorators.py` — тесты декораторов `@log_calls`, `@count_calls`, `@retry` и сохранения метаданных (`functools.wraps`);
- `tests/test_analyzers.py` — тесты класса-анализатора (`__len__`, `__call__`, `__str__`, `history()`);
- `tests/test_pipeline.py` — тесты класса-конвейера (`process()`, `__len__`, `__iter__`);
- `tests/test_edge_cases.py` — тесты граничных случаев и обработки исключений.

Запуск всех тестов с подробным выводом:

```bash
pytest tests/ -v
```

## Автор и репозиторий

* **Автор:** Исламова Вероника Валерьевна, группа ИТ-7
* **GitHub:** https://github.com/eritenshi/store-cli-lr12

## Команды для демонстрации и проверки на защите

### 1. Вывод архитектуры (структуры) проекта в терминале PowerShell

    Get-ChildItem -Recurse -Name | Where-Object { $_ -notmatch '(\.venv|\.git|__pycache__|\.idea)' }

### 2. Справка CLI и запуск модульных тестов

    python main.py --help
    python -m unittest discover tests -v

### 3. Запуск всех режимов работы (`process`, `analyze`, `stats`)

    python main.py -i data/input.json -o data/output.json --mode process --category "Электроника" --discount 10 --tax 0.20 -v
    python main.py -i data/input.json --mode analyze --category "Электроника" --discount 10
    python main.py -i data/input.json --mode stats

### 4. Проверка негативных сценариев (коды выхода 1, 0, 3, 2) и журнала `app.log`

    python main.py -i missing.json; echo "Код выхода: $LASTEXITCODE"
    python main.py -i data/; echo "Код выхода: $LASTEXITCODE"
    "" | Out-File -Encoding utf8 data/empty.json; python main.py -i data/empty.json; echo "Код выхода: $LASTEXITCODE"
    "{ broken" | Out-File -Encoding utf8 data/broken.json; python main.py -i data/broken.json; echo "Код выхода: $LASTEXITCODE"
    "[]" | Out-File -Encoding utf8 data/readonly.json; attrib +R data/readonly.json; python main.py -i data/input.json -o data/readonly.json; echo "Код выхода: $LASTEXITCODE"
    attrib -R data/readonly.json; Remove-Item data/empty.json, data/broken.json, data/readonly.json
    Get-Content data/app.log -Tail 15 -Encoding UTF8

## Логирование

Проект использует стандартный модуль `logging`, настроенный в `src/storecli/logger.py` (функция `setup_logging`).

* **Формат записи:** `[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение`.
* **Уровни логирования:**
  * `DEBUG` — аргументы запуска, пошаговый прогресс `CheckoutPipeline.process()` и вызовы декоратора `@log_calls` (включается в консоли флагом `-v` / `--verbose`).
  * `INFO` — запуск утилиты, загрузка входного файла, сохранение результата, вывод режимов `analyze` и `stats`, успешное завершение.
  * `WARNING` — пустой входной файл, отсутствие заданных фильтров, повторные попытки `@retry`.
  * `ERROR` — ошибки входного/выходного файла и повреждённый JSON.
* **Вывод:** одновременно в консоль (`StreamHandler`) и в файл `data/app.log` (`FileHandler`, режим дозаписи `"a"`, кодировка `utf-8`, уровень `DEBUG`).

## Отладка

Отладка варианта `Closure_6` выполнена в PyCharm без использования `print()`:

1. Откройте `buggy_closure_6.py` и кликните слева от номера нужной строки, чтобы поставить красную точку останова (breakpoint).
2. Запустите отладку сочетанием клавиш `Shift + F9`.
3. Выполняйте код пошагово (`F8` — Step Over, `F7` — Step Into) и контролируйте значения переменных в панели **Variables**.

Подробная таблица всех 7 найденных и исправленных багов находится в файле `REPORT_DEBUGGING.md`.

## Профилирование

Замер производительности через `cProfile` и `timeit`:

    python -m cProfile -s cumulative main.py -i data/input.json --mode process --category "Электроника" --discount 10 --tax 0.20
    python -c "import sys, timeit; sys.path.insert(0, 'src'); from storecli.factories import create_category_filter; items = [{'name': f'T{i}', 'category': 'Электроника', 'price': 100.0} for i in range(100)]; print(timeit.timeit(lambda: create_category_filter('Электроника')(items), number=1000))"

Полные результаты замеров и рекомендации по оптимизации приведены в файле `REPORT_PROFILING.md`.

## Команды для демонстрации ЛР № 11 на защите

### 1. Запуск тестов и отчёт о покрытии кода

    pytest tests/ -v 
    coverage run --source=src/storecli -m pytest tests/ -v
    coverage report


### 2. Сравнение вывода логов без `-v` (`INFO`) и с `-v` (`DEBUG`)

    python main.py -i data/input.json --mode process --category "Электроника" --discount 10 --tax 0.20
    python main.py -i data/input.json --mode process --category "Электроника" --discount 10 --tax 0.20 -v
    Get-Content data/app.log -Tail 12 -Encoding UTF8

### 3. Профилирование через `cProfile` (топ функций по `cumtime`)

    python -m cProfile -s cumulative main.py -i data/input.json --mode process --category "Электроника" --discount 10 --tax 0.20 | Select-Object -First 22

### 4. Замеры скорости фабрик и режимов через `timeit`

    python -c "import sys, timeit; sys.path.insert(0, 'src'); from storecli.factories import create_category_filter, create_discount_applier, create_tax_calculator; items = [{'name': f'Товар {i}', 'category': 'Электроника' if i % 2 == 0 else 'Техника', 'price': 1000.0 + i} for i in range(100)]; print('filter 1000x:', round(timeit.timeit(lambda: create_category_filter('Электроника')(items), number=1000), 4), 's'); print('discount 1000x:', round(timeit.timeit(lambda: create_discount_applier(10)(items), number=1000), 4), 's'); print('tax 1000x:', round(timeit.timeit(lambda: create_tax_calculator(0.2)(items), number=1000), 4), 's')"
    python -c "import logging, timeit, main; logging.disable(logging.CRITICAL); print('process 50x:', round(timeit.timeit(lambda: main.main(['-i', 'data/input.json', '-o', 'data/output.json', '--mode', 'process', '--category', 'Электроника', '--discount', '10', '--tax', '0.2']), number=50), 4), 's'); print('analyze 50x:', round(timeit.timeit(lambda: main.main(['-i', 'data/input.json', '--mode', 'analyze', '--category', 'Электроника', '--discount', '10', '--tax', '0.2']), number=50), 4), 's'); print('stats 50x:', round(timeit.timeit(lambda: main.main(['-i', 'data/input.json', '--mode', 'stats']), number=50), 4), 's')"

## Покрытие кода

```bash
coverage run -m pytest tests/ -v
coverage report
```

Результат замера:

```text
Name                                     Stmts   Miss  Cover
------------------------------------------------------------
src\storecli\__init__.py                     7      0   100%
src\storecli\analyzers\__init__.py           2      0   100%
src\storecli\analyzers\analyzer.py          23      0   100%
src\storecli\decorators\__init__.py          2      0   100%
src\storecli\decorators\tools.py            40      1    98%
src\storecli\factories\__init__.py           2      0   100%
src\storecli\factories\transformers.py      25      0   100%
src\storecli\logger.py                      20      0   100%
src\storecli\pipeline\__init__.py            2      0   100%
src\storecli\pipeline\processor.py          18      0   100%
------------------------------------------------------------
TOTAL                                      141      1    99%
```

**Анализ покрытия:** общее покрытие составляет **99%** (при требовании ≥ 70%). Все модули пакета покрыты на **100%**, кроме `src/storecli/decorators/tools.py` (**98%**) — единственная непокрытая строка относится к защитной ветке декоратора, не возникающей в стандартных сценариях. Подробный отчёт приведён в [REPORT_COVERAGE.md](REPORT_COVERAGE.md).
