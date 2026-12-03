# Практическая работа № 6. Автоматизированное тестирование с Pytest

Квашнин Виталий Романович, группа 23 ИС41.

## Запуск в Windows

Распакуйте архив и откройте папку работы в VS Code. В терминале PowerShell
выполните команды ниже. Для создания виртуальной среды нужен Python 3.12
или новее, доступный по команде `python`.

```powershell
cd pytest_lab
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest==9.2.0
.\.venv\Scripts\python.exe run_checks.py
```

Скрипт выполнит ручную проверку, полный прогон и прогон без метки `slow`.
Журнал повторного запуска сохраняется в `test_results.txt` рядом с этим README.
В каталоге `screenshots` лежат три кадра с результатами запуска в Windows.

## Исходные материалы

[Практическая работа № 6](https://github.com/AlexSkoruk/Novosibirsk-Machine-Building-College/blob/main/Software%20development%20tools%20(ISRPO)/%D0%9F%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D0%BA%D0%B0/%D0%9F%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F%20%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%B0%20%E2%84%966.docx) содержит готовый код библиотеки, сценарий ручной проверки и примеры тестов.

## Иллюстрации запуска в Windows

Панель задач на этих изображениях добавлена при редактировании.

- [Ручная проверка](screenshots/examples/03_manual_check-taskbar.png)
- [Полный прогон](screenshots/examples/04_all_15_tests-taskbar.png)
- [Прогон без slow](screenshots/examples/05_without_slow-taskbar.png)
