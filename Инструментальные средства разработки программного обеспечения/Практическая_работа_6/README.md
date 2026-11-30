# Практическая работа №6. Автоматизированное тестирование с Pytest

Квашнин Виталий Романович, группа 23 ИС41.

- [Отчёт PDF](PR6_Kvashnin.pdf) с приложением. В приложении приведены три кадра прогона одногруппника в Windows.
- [Исходный код библиотеки из задания](pytest_lab/library.py) и [ручная проверка](pytest_lab/check_product.py)
- [Тесты Pytest](pytest_lab/test_library.py) и [результаты запуска](test_results.txt)

## Иллюстрации

- Код библиотеки — [начало](screenshots/01_library_top.png), [продолжение](screenshots/01_library_bottom.png).
- Код тестов — [начало](screenshots/02_tests_top.png), [середина](screenshots/02_tests_middle.png), [конец](screenshots/02_tests_bottom.png).
- Вывод команд — [ручная проверка](screenshots/03_manual_check.png), [полный прогон](screenshots/04_all_15_tests.png), [прогон без slow](screenshots/05_without_slow.png).

Иллюстрации подготовлены из исходников работы и вывода команд в Linux.

## Запуск

В Python 3 установите Pytest и выполните команды из папки этой работы.

```bash
cd pytest_lab
python -m pip install pytest
python check_product.py
python -m pytest -v
python -m pytest -v -m "not slow"
```

Ручная проверка показала, что поиск, подсчёт и удаление книг работают. Все 15 тестов прошли. При запуске с фильтром `not slow` прошли 14 тестов, один исключён из запуска.
