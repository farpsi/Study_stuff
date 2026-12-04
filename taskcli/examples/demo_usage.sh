#!/usr/bin/env bash
#Примеры запуска playlistcli
# ! Запускать утилиту нужно из корня проекта: bash examples/demo_usage.sh 
set -e
export PYTHONPATH=src
echo "Справка"
python main.py --help
echo
echo "Фильтр по жанру rock (Режим process)"
python main.py -i data/input.json -o data/output.json --mode process --genre rock -v
echo
echo "Несколько фильтров (Режим process)"
python main.py -i data/input.json -o data/output.json --mode process --genre rock --max-duration 220 --min-bpm 90 max-bpm 120
echo
echo "История операций (Режим analyze)"
python main.py -i data/input.json --mode analyze --genre rock
echo
echo "Сводная статистика (Режим stats)"
python main.py -i data/input.json --mode stats
echo
echo "Обработка ошибок: отсутствует файл (ожидается код 1)"
python main.py -i missing.json || echo "код выхода: $?"
echo
echo "Обработка ошибок: битый json (ожидается код 3)"
echo "{ битый" > data/broken.json
python main.py -i data/broken.json || echo "код выхода:$?"
echo
echo "Готово. Результаты: data/output.json, лог: data/app.log"
