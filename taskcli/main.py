"""CLI-утилита"""
import argparse
import json
import sys
from pathlib import Path

from playlistcli.fileio import load_data,  save_data, write_log 
from playlistcli import __version__
from playlistcli.factories import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
    create_pipeline,
)
from playlistcli.pipeline import MusicPipeline
from playlistcli.analyzers import Playlist

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="CLI для фильтрации плейлиста",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("-i", "--input", required=True, type=str,
                        help="Путь к входному JSON-файлу с треками")
    parser.add_argument("-o", "--output", default="data/output.json", type=str,
                        help="Путь к выходному файлу")
    parser.add_argument("-m", "--mode", default="process",
                        choices=["process", "analyze", "stats"],
                        help="Режим работы")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="Подробный вывод")
    # специфичные аргументы (от фабрик)
    parser.add_argument("--genre", type=str, default=None,
                        help="Фильтр по жанру, например rock")
    parser.add_argument("--max-duration", type=int, default=None,
                        help="Максимальная длительность трека в секундах")
    parser.add_argument("--min-bpm", type=int, default=None,
                        help="Минимальный BPM")
    parser.add_argument("--max-bpm", type=int, default=None,
                        help="Максимальный BPM")
    return parser.parse_args()


def build_filters(args) -> list:
    """Собирает список предикатов из аргументов CLI"""
    filters = []
    if args.genre is not None:
        filters.append(create_genre_filter(args.genre))
    if args.max_duration is not None:
        filters.append(create_duration_filter(args.max_duration))
    if args.min_bpm is not None or args.max_bpm is not None:
        min_bpm = args.min_bpm if args.min_bpm is not None else 0
        max_bpm = args.max_bpm if args.max_bpm is not None else 10**9
        filters.append(create_bpm_filter(min_bpm, max_bpm))
    return filters


def mode_process(data, args):
    filters = build_filters(args)
    if not filters:
        print("Фильтры не заданы — возвращаю исходные данные")
        return data

    current = data
    for f in filters:
        before = len(current)
        current = [t for t in current if f(t)]
        after = len(current)
        name = getattr(f, "__name__","filter")
        write_log("INFO", f'Фильтр {name}: {before} -> {after}')
        if args.verbose:
            print(f'[FILTER] {name}: {before} -> {after}')
    return current
    #pipeline = MusicPipeline(filters)
    #return pipeline.process(data)


def mode_analyze(data, args):
    pl = Playlist(data)
    for f in build_filters(args):
        pl(f)
    print(f"Размер после анализа: {len(pl)}")
    for h in pl.history():
        print(f"  {h}")
    return pl.tracks


def mode_stats(data, args):
    print(f"Всего треков: {len(data)}")
    if data:
        durations = [t.get("duration", 0) for t in data]
        bpms = [t.get("bpm", 0) for t in data]
        genres = {t.get("genre", "?") for t in data}
        print(f"Длительность: min={min(durations)}, max={max(durations)}")
        print(f"BPM: min={min(bpms)}, max={max(bpms)}")
        print(f"Уникальных жанров: {len(genres)} — {sorted(genres)}")
    return data


def main() -> int:
    args = parse_args()
    write_log("INFO",f"Запуск playlistcli {__version__}")
    write_log("INFO",f"Аргументы: {args}")
    if args.verbose:
        print(f"Версия: {__version__}")
        print(f"Аргументы: {args}")

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Файл не найден: {input_path}", file=sys.stderr)
        return 1
    if input_path.is_dir():
        print(f"Указан путь к папке: {input_path}", file=sys.stderr)
        return 1
    try:
        text = input_path.read_text(encoding="utf-8")
        data = json.loads(text) if text.strip() else []
        if not text.strip():
            print(f"Файл пустой: {input_path}")
    except json.JSONDecodeError as e:
        print(f"Некорректный JSON: {e}", file=sys.stderr)
        return 3
    except PermissionError:
        print(f"Нет прав на чтение: {input_path}", file=sys.stderr)
        return 1
    except FileNotFoundError as e:
        write_log('ERROR', str(e))
        print(f'{e}', file=sys.stderr)
        return 1
    try:
        data = load_data(Path(args.input))
    except FileNotFoundError as e:
        write_log('ERROR', str(e))
        print(f'{e}', file = sys.stderr)
        return 1
    except IsADirectoryError as e:
        write_log("ERROR", str(e))
        print(f'{e}', file=sys.stderr)
        return 1
    except PermissionError as e:
        write_log("ERROR", str(e))
        print(f'{e}', file=sys.stderr)
        return 1
    except ValueError as e:
        write_log("ERROR", str(e))
        print(f'{e}', file = sys.stderr)
        return 3
    write_log("INFO", f"Загружено {len(data)} треков из {args.input}")

    if args.mode == "process":
        result = mode_process(data, args)
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
    else:
        result = mode_stats(data, args)

    if args.mode == "process":
        try:
            save_data(Path(args.output), result)
            write_log("INFO", f'Сохранено {len(result)} треков в {args.output}')
            print(f"Записано в {args.output}")
        except PermissionError as e:
            write_log("ERROR", str(e))
            print(f'{e}', file= sys.stderr)
            return 2
        
    if args.mode == "process":
        out_path = Path(args.output)
        try:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(
                json.dumps(result, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            print(f"Записано в {out_path}")
        except PermissionError:
            print(f"Нет прав на запись: {out_path}", file=sys.stderr)
            return 2
    write_log("INFO", "Завершение работы")
    return 0


if __name__ == "__main__":
    sys.exit(main())