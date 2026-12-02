# qa-tests
# Мои первые автотесты на Python + pytest

Коллекция учебных автотестов, написанных в процессе обучения QA-автоматизации.

## Что внутри

- `test_login.py` — параметризованные тесты формы логина (классы эквивалентности, граничные значения)
- `test_api.py` — тесты GET-запросов к JSONPlaceholder API
- `test_calc.py` — тесты функции расчёта стоимости заказа с доставкой
- `conftest.py` — общая фикстура с тестовыми данными корзины

## Стек

- Python 3.12
- pytest
- requests

## Как запустить

```bash
pip install pytest requests
python -m pytest -v
