# playlistcli
CLI-утилита для фильтрации и анализа плейлиста

![Python](https://img.shields.io/badge/python-3.14%2B-blue)
[![License: GPL v3](https://img.shields.io/badge/License-GPL%20v3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0.en.svg)
![Tests](https://img.shields.io/badge/tests-41%20passed-brightgreen)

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
cd ~/Study_stuff/taskcli
PYTHONPATH=src python main.py --help
```

### Запуск режима "process" (фильтр + запись)
```bash
PYTHONPATH=src python main.py \
-i data/tracks.json \
-o data/output.json \
--mode process \
--genre rock \
--max-duration 220 \
--min-bpm 90 \
--max-bpm 120 \
-v
```
Читает "data/tracks.json", оставляет треки жанра "rock" длительностью не больше 220 секунд BPM в диапазоне от 90 до 120 секунд, записывает в "data/output.json" . Флаг "-v" включает подробный вывод.

### Режим "analyze" (фильтр через анализатор)
```bash
PYTHONPATH=src python main.py \
-i data/tracks.json \
--mode analyze \
--genre rock
```
Применяет фильтры через "Playlist" (класс-анализатор из ЛР №8), показывает историю операций и итоговый размер.

### РЕЖИМ "stats" (сводная статистика)
```bash
PYTHONPATH=src python main.py -i data/tracks.json --mode stats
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

Уровни: "INFO", "WARNING", "ERROR", "DEBUG". Флаг "-v" включает DEBUG в консоли; в файл `data/app.log` всегда пишется DEBUG (режим append)
## ТЕСТЫ

```bash
pip install -r requirements.txt
pytest tests/ -v
```
41 тест, покрывают фабрики, декораторы, аналиазтор и конвейер.

## ПОКРЫТИЕ
```
bash
coverage run -m pytest tests/ -v
coverage report
coverage html   # открыть htmlcov/index.html
```

## СТРУКТУРА ПРОЕКТА
```
taskcli/
├── main.py
├── src/playlistcli/
│   ├── __init__.py
│   ├── logger.py
│   ├── fileio.py
│   ├── factories/transformers.py
│   ├── decorators/tools.py
│   ├── analyzers/analyzer.py
│   └── pipeline/processor.py
├── tests/
│   ├── conftest.py
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   └── test_edge_cases.py
├── data/
│   ├── tracks.json
│   └── app.log
├── requirements.txt
└── README.md
```
## ЛИЦЕНЗИЯ

GPL-3.0 см. [LICENSE](LICENSE)

## ОТЧЁТ
### Отладка

| № | строка кода | как проявляется | как нашёл (отладчик) | как исправил |
|---|---|---|---|---|
| 1 | 31 строка | тест 1: 4 трека вместо 2 (проходили все, кроме rock) | Breakpoint в genre_filter, Step Over по list comprehension, в Variables увидела 'rock' != 'rock' -> False | заменила != на == |
| 2 | 39 строка | тест 2: 5 треков вместо 2 (все проходили) | Breakpoint в duration_filter, p t.get('length', 0) -> всегда 0, 0 <= 200 = True | заменила " length " на " duration " |
| 3 | 47 строка | тест 3: 3 трека вместо 5 (отсекались границы 60 и 128) | Breakpoint, p t['bpm'] для «Рассвета» = 60, 60 < 60 = False | заменила <= с обоих сторона |
| 4 | 55 строка | тест 4: 0 (или 1) трек, средний фильтр не применялся | Breakpoint в pipeline, p len(selected) -> 2 вместо 3 | for f in filters: |
| 5 | 111 строка | тест 5: playlist2.history() непустая после фильтрации playlist1 | Breakpoint в __init__, p id(history) для двух объектов -> одинаковый | history=None, list(history) if history else [] |
| 6 | 121 строка | тест 6: len=1120 вместо 5 | Breakpoint, p sum(...) -> 1120, ожидалось 5 | return len(self._tracks) |
| 7 | 158 строка | тест 7: type(result[0]) = str, ожидался dict | Breakpoint на return, Step Over, в Variables current - dict, возврат - str | return current |

*Для поиска и устранения багов использовала VS Code breakpoint кликом слева от строки + F5*

### Профилирование

![cumtime](image.png)

| № | функция | ncalls | tottime | cumtime | доля cumtime | что делает |
|---|---|---|---|---|---|---|
|1| process | 1000 | 0.009| 0.020 | 100 % | главный цикл конвейера: перебирает фильтры, вызывает их, логирует шаги |
|2| genre_filter | 5000 | 0.004 | 0.006 | 30 % | фильтр по жанру: нормализует строку, сравнивает |
|3| logging.debug | 4000 | 0.001 | 0.002 | 10 % | логирование каждого шага process() |
|4| dict.get | 10000 | 0.002 | 0.002 | 10 % | доступ к полям трека |
|5| len | 9000 | 0.001 | 0.001 | 5 % | подсчёт длины списка треков на каждом шаге |

### timeit

process: 0.0044 сек / 1000 вызовов
analyze: 0.0038 сек / 1000 вызовов
stats: 0.0026 сек / 1000 вызовов

### Выводы

1. Главное узкое место - genre_filter (30% cumtime): нормализация жанра (lower + strip) выполняется при каждом вызове, хотя данные не меняются. Рекомендация: кэшировать нормализованные жанры через functools.lru_cache или нормализовать жанры один раз при загрузке (load_data).

2. Логирование в цикле process - 15% cumtime: logger.debug + isEnabledFor на каждом шаге. Рекомендация: логировать итог (logger.debug("process: %d -> %d", len(tracks), len(current))) вместо каждого шага, либо проверять logger.isEnabledFor(logging.DEBUG) перед тяжёлым форматированием.

3. dict.get - 10000 вызовов: при больших данных станет узким местом. Рекомендация: operator.itemgetter или предварительное извлечение полей.

4. process сам по себе не оптимизируется - он агрегирует время фильтров; оптимизировать нужно genre_filter и логирование.

# Отчёт о покрытии кода (ЛР №12)

## Команда
coverage run -m pytest tests/ -v
coverage report

## Результат
```
$coverage report
Name                                        Stmts   Miss  Cover
---------------------------------------------------------------
src\playlistcli\__init__.py                     4      0   100%
src\playlistcli\analyzers\__init__.py           2      0   100%
src\playlistcli\analyzers\analyzer.py          25      2    92%
src\playlistcli\decorators\__init__.py          2      0   100%
src\playlistcli\decorators\tools.py            42      3    93%
src\playlistcli\factories\__init__.py           2      0   100%
src\playlistcli\factories\transformers.py      28      0   100%
src\playlistcli\fileio.py                      31     14    55%
src\playlistcli\pipeline\__init__.py            2      0   100%
src\playlistcli\pipeline\processor.py          22      0   100%
tests\__init__.py                               0      0   100%
tests\conftest.py                              14      0   100%
tests\test_analyzers.py                        21      0   100%
tests\test_decorators.py                       43      1    98%
tests\test_edge_cases.py                       34      0   100%
tests\test_factories.py                        40      0   100%
tests\test_pipeline.py                         16      0   100%
---------------------------------------------------------------
TOTAL                                         328     20    94%
```

## Анализ
- **Хуже всего покрыт `fileio.py` (55%)** - непокрытые ветки ошибок (IsADirectoryError, PermissionError, пустой файл, save_data).
- **`analyzer.py` (92%)** - ветка «... и ещё N треков»; tools.py (93%) - kwargs в log_calls.
- **Лучше всего покрыты `transformers.py`, `processor.py`, `__init__.py` - 100%**
## Вывод
Итоговое покрытие - 94% (≥ 70%). Основные модули (factories, analyzers, pipeline) покрыты > 83%. Узкое место программы: fileio.py. 

## ССЫЛКА НА РЕПОЗИТОРИЙ 

https://github.com/farpsi/Study_stuff

