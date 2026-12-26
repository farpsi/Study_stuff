"""CLI-утилита"""
import argparse
import logging
import json
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))
    
from playlistcli.fileio import load_data,  save_data
from playlistcli import __version__
from playlistcli.factories import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
)
from playlistcli.pipeline import MusicPipeline
from playlistcli.analyzers import Playlist
from playlistcli.logger import setup_logging

logger = logging.getLogger("playlistcli")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI для фильтрации плейлиста",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("-i", "--input", required=True, type=Path,
                        help="Путь к входному JSON-файлу с треками")
    parser.add_argument("-o", "--output", default="data/output.json", type=Path,
                        help="Путь к выходному файлу")
    parser.add_argument("-m", "--mode", default="process",
                        choices=["process", "analyze", "stats"],
                        help="Режим работы")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="Включить DEBUG-логи в консоли")
    # фильтры
    parser.add_argument("--genre", type=str, default=None,
                        help="Фильтр по жанру, например rock")
    parser.add_argument("--max-duration", type=int, default=None,
                        help="Максимальная длительность трека в секундах")
    parser.add_argument("--min-bpm", type=int, default=None,
                        help="Минимальный BPM")
    parser.add_argument("--max-bpm", type=int, default=None,
                        help="Максимальный BPM")
    return parser  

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


def mode_process(data:list, args: argparse.Namespace):
    filters = build_filters(args)
    if not filters:
        logger.info("Фильтры не заданы — возвращаю исходные данные")
        return data
    pipeline = MusicPipeline(filters)
    return pipeline.process(data)


def mode_analyze(data, args: argparse.Namespace):
    pl = Playlist(data)
    for f in build_filters(args):
        pl(f)
    logger.info("Размер после анализа: %d", len(pl))
    for h in pl.history():
        logger.debug("  %s",h)
    return pl.tracks


def mode_stats(data, args):
    logger.info("Всего треков: %d", len(data))
    if data:
        durations = [t.get("duration", 0) for t in data]
        bpms = [t.get("bpm", 0) for t in data]
        genres = {t.get("genre", "?") for t in data}
        logger.info("Длительность: min=%d, max=%d", min(durations), max(durations))
        logger.info("BPM: min=%d, max=%d", min(bpms), max(bpms))
        logger.info("Уникальных жанров: %d - %s", len(genres), sorted(genres))
    return data

def _load(input_path: Path) -> list:
    """Читает JSON через load_data, возвращает список треков.
    Бросает исключения — их ловит main()"""
    return load_data(input_path)


def _save(output_path: Path, data: list) -> None:
    """Сохраняет через save_data (единая точка записи)"""
    save_data(output_path, data)


def main() -> int:
    args = build_parser().parse_args()

    # логирование - в самом начале
    logger = setup_logging(Path("data/app.log"), verbose=args.verbose)
    logger.info("Запуск приложения, режим: %s", args.mode)
    logger.debug("Аргументы CLI: %s", vars(args))
    logger.debug("Версия playlistcli: %s", __version__)

    # загрузка
    try:
        data = _load(args.input)
    except FileNotFoundError as e:
        logger.error("Файл не найден: %s", e)
        return 1
    except IsADirectoryError as e:
        logger.error("Указан путь к папке: %s", e)
        return 1
    except PermissionError as e:
        logger.error("Нет прав на чтение: %s", e)
        return 1
    except json.JSONDecodeError as e:
        logger.error("Некорректный JSON: %s", e)
        return 3
    except ValueError as e:
        logger.error("Ошибка данных: %s", e)
        return 3

    if not data:
        logger.warning("Файл пуст или не содержит треков: %s", args.input)
    logger.info("Загружено %d треков из %s", len(data), args.input)

    # обработка
    if args.mode == "process":
        result = mode_process(data, args)
        try:
            _save(args.output, result)
        except PermissionError as e:
            logger.error("Нет прав на запись: %s", e)
            return 2
        logger.info("Сохранено %d треков в %s", len(result), args.output)
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
    else:
        result = mode_stats(data, args)

    logger.info("Завершение работы")
    return 0


if __name__ == "__main__":
    sys.exit(main())