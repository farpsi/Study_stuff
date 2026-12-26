"""timeit-замеры фильтров (ЛР №11, Этап 3)."""
import timeit
import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
for _c in [_here / "taskcli" / "src", _here / "src", _here.parent / "src"]:
    if (_c / "playlistcli" / "fileio.py").exists():
        sys.path.insert(0, str(_c))
        break

from playlistcli.factories import (
    create_genre_filter, create_duration_filter, create_bpm_filter
)
from playlistcli.fileio import load_data

data = load_data(Path("data/tracks.json"))

tests = [
    ("genre_filter('rock')", lambda: create_genre_filter("rock")(data)),
    ("duration_filter(200)", lambda: create_duration_filter(200)(data)),
    ("bpm_filter(60,128)", lambda: create_bpm_filter(60, 128)(data)),
]
for name, fn in tests:
    t = timeit.timeit(fn, number=1000)
    print(f"{name}: {t:.4f} сек / 1000 вызовов")