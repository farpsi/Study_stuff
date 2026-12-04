from pathlib import Path
import json
from datetime import datetime

LOG_PATH = Path("data/app.log")

def load_data(path: Path) -> list:
    """Читает JSON-файл с треками
    Возвращает список треков (list[dict])
    Пустой файл → [] + предупреждение в stdout
    Исключения:
    FileNotFoundError: файл не существует
    IsADirectoryError: путь указывает на папку
    PermissionError: нет прав на чтение
    ValueError: битый JSON или неверная структура
    """
    #Файл не существует
    if not path.exists():
        raise FileNotFoundError(f"Файл не найден: {path}")

    #В случае если указана папка
    if path.is_dir():
        raise IsADirectoryError(f"Указан путь к папке, а не к файлу: {path}")

    #Чтение с обработкой прав
    try:
        text = path.read_text(encoding="utf-8")
    except PermissionError:
        raise PermissionError(f"Нет прав на чтение: {path}")

    #Пустой файл -> [] + предупреждение
    if not text.strip():
        print(f"Файл пустой: {path}")
        return []

    #Парсинг JSON
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"Некорректный JSON в {path}: {e}") from e

    #Проверка структуры
    if not isinstance(data, list):
        raise ValueError(
            f"Ожидался список треков (list), получено {type(data).__name__}: {path}"
        )

    return data

def save_data(path: Path, data: list) -> None:
    """Сохраняет треки в JSON

    Создаёт папку, если её нет (mkdir(parents=True, exist_ok=True))

    Исключения:
        PermissionError: нет прав на запись
    """
    try:
        #Создаёт папку, если её нет
        path.parent.mkdir(parents=True, exist_ok=True)

        #Записывает JSON с отступами
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    except PermissionError:
        raise PermissionError(f"Нет прав на запись: {path}")

def write_log(level: str, message: str) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with LOG_PATH.open('a', encoding='utf-8') as f:
        f.write(f'[{timestamp}] [{level}] {message}\n')