# Отчёт о тестировании и покрытии кода (ЛР № 12)

## Результаты запуска тестов
Все **28 модульных тестов** успешно пройдены (`pytest tests/ -v`).

## Таблица покрытия кода (`coverage report`)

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
