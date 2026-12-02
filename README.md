# Дипломный проект. Задание 1: Юнит-тесты

Юнит-тесты для проверки класса `Burger` сервиса **Stellar Burgers**.

## Структура проекта
* `praktikum/` — исходный код программы.
* `tests/` — тесты для класса `Burger` (`test_burger.py`).
* `htmlcov/` — отчёт о покрытии кода тестами (покрытие 100%).

## Запуск тестов

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Запустите тесты:
   ```bash
   pytest
   ```

3. Сформируйте отчёт о покрытии:
   ```bash
   pytest --cov=praktikum.burger --cov-report=html
   ```
