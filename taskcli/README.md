# playlistcli
CLI-утилита для фильтрации и анализа плейлиста

![Python](https://img.shields.io/badge/python-3.14%2B-blue)
[![License: GPL v3](https://img.shields.io/badge/License-GPL%20v3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0.en.svg)
![Tests](https://img.shields.io/badge/tests-27%20passed-brightgreen)

## О ПРОЕКТЕ
"playlistcli" - утилита, которая читает файл с треками (в формате json) и применяет к нему фильтры по жанру, длительности, BPM, сохраняет результат.
Поддерживает три режима: "analyze" (фильтр через анализ + история), "process" (фильтр + запись), "stats" (сводная статистика).
Сам проект является результатом рефакторинга Лабораторной работы №8 (вариант 5) в пакет с CLI-интерфейсом.

## ВАРИАНТ 
| ПАРАМЕТР | ЗНАЧЕНИЕ |
|----------|---------|
| ПРЕДМЕТНАЯ ОБЛАСТЬ | ТРЕКИ/ ПЛЕЙЛИСТ |
| ТИП ВХОДЯЩИХ ДАННЫХ | list [dict] #список треков, где каждый трек - словарь с полями "title", "genre", "duration", "bpm" |
|ФОРМАТ ФАЙЛА|".json" #условие выбора обусловлено тем, что каждый трек имеет несколько полей и JSON удобно хранит структурированные записи|
| ПАРАМЕТРЫ ФИЛЬТРАЦИИ | "--genre", "--max-duration", "--min-bpm", "--max-bpm" |

## УСТАНОВКА
Зависимостей нет, используется стандартная библиотека Python 3.14+

```bash
git clone https://github.com/farpsi/Study_stuff.git
cd Study_stuff
```

## ЗАПУСК
Все команды выполняются из корня проекта с "PYTHONPATH=src" (пакет лежит в "src/playlistcli", "main.py" в корне)

### СПРАВКА
```bash 
PYTHONPATH=src python main.py --help
```

### Запуск режима "process" (фильтр + запись)
```bash
PYTHONPATH=src python main.py \
-i data/input.json \
-o data/output.json \
--mode process \
--genre rock \
--max-duration 220 \
--min-bpm 90 \
--max-bpm 120 \
-v
```
Читает "data/input.json", оставляет треки жанра "rock" длительностью не больше 220 секунд BPM в диапазоне от 90 до 120 секунд, записывает в "data/output.json" . Флаг "-v" включает подробный вывод.

### Режим "analyze" (фильтр через анализатор)
```bash
PYTHONPATH=src python main.py \
-i data/input.jsonn \
--mode analyze \
--genre rock
```
Применяет фильтры через "Playlist" (класс-анализатор из ЛР №8), показывает историю операций и итоговый размер.

### РЕЖИМ "stats" (сводная статистика)
```bash
PYTHONPATH=src python main.py -i data/input.json --mode stats
```
Показывает:
- общее количество треков;
- диапазон длительности (от min до max);
- диапазон BPM (min/max);
- количество уникальных жанров и их список.

Эти показатели дают представления и "профиле" коллекции - её разнообразие по жанрам, разброс по длительности и темпу.
## АРГУМЕНТЫ CLI
| АРГУМЕНТЫ | КОРОТКИЙ | ТИП | ПО УМОЛЧАНИЮ | ОПИСАНИЕ |
|---|---|---|---|---|
| "--input" | "-i" | str | - (обязательный) | ПУТЬ К ВХОДНОМУ ФАЙЛУ (json) С ТРЕКАМИ |
| "--output" | "-o" | str | "data/output.json"| ПУТЬ К ВЫХОДНОМУ ФАЙЛУ|
| "--mode" | "-m" |choises: "process", "stats", "analyze" | "process" | РЕЖИМ РАБОТЫ |
| "--verbose" | "-v" | флаг | "False" | ПОДРОБНЫЙ ВЫВОД |
| "--genre" | - | str | "None" | ФИЛЬТР ПО ЖАНРУ |
| "--max-duration" | - | int | "None" | МАКСИМАЛЬНАЯ ДЛИТЕЛЬНОСТЬ ТРЕКА В СЕКУНДАХ |
| "--min-bpm" | - | int | "None" | МИНИМАЛЬНЫЙ BPM |
| "--max-bpm" | - | int |"None"| МАКСИМАЛЬНЫЙ BPM |

Если ни один фильтр не задан - выводится предупреждение, данные возвращаются без изменений ( это не ошибка ).

## КОДЫ ВЫХОДА
| КОД | ЗНАЧЕНИЕ |
|---|---|
| "0" | Успешное выполнение (вкл. пустой файл с предупреждением) |
| "1" | Файл не найден, это папка или нет прав на чтение |
| "2"| Нет прав на запись |
| "3" | Битый файл JSON или неверная структура |

## ЛОГИРОВАНИЕ

Все действия пишутся в "data/app.log" в формате:
```
[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение
```

Уровни: "INFO", "WARNING", "ERROR". Логируются запуск, аргументы, загрузка данных, каждый применённый фильтр, сохранение, завершение и все ошибки. 

## ТЕСТЫ

```bash
PYTHONPATH=src:. python -m unittest discover tests -v
```
27 тестов, покрывают фабрики, декораторы, аналиазтор и конвейер.

## СТРУКТУРА ПРОЕКТА

`taskcli/` #точка входа CLI
- `data/` 
  - `app.log` #журнал (в .gitignore)
  - `input.json` #входные данные (коммитится)
  - `input.txt`
  - `output.txt`
  - `output.json` #результат (в .gitignore)
- `examples/` 
  - `demo_usage.py` #примеры запуска
  - `demo_usage.sh`
- `src/playlistcli/`
  - `analyzers/` # class Playlist
     - `__init__.py`
     - `analyzer.py`
  - `decorators/` #декораторы @log_calls, count_calls, retry
    - `__init__.py`
    - `tools.py`
  - `factories/` # фабрики-замыкания
    - `__init__.py`
    - `transformers.py`
  - `pipeline/` #class MusicPipeline
  - `__init__.py` #версия + публичный API
  - `fileio.py` #load_data, save_data, write_log
- `tests/` # 27 unit-тестов
  - `__init__.py`
  - `fixtures.py`
  - `test_analyzers.py`
  - `test_decorators.py`
  - `test_factories.py`
  - `test_pipeline.py` 
- `LICENSE`
- `README.md`
- `main.py`
- `requermets.txt`
## ЛИЦЕНЗИЯ

GPL-3.0 см. [LICENSE] (LICENSE)

## ССЫЛКА НА РЕПОЗИТОРИЙ 

https://github.com/farpsi/Study_stuff
