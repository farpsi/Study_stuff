"""Профилирование фильтрации (ЛР №11, Этап 3)."""
import cProfile
import pstats
from io import StringIO
import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
_candidates = [
    _here / "taskcli" / "src",   # ← настоящий пакет
    _here / "src",
    _here.parent / "src",
    _here / "taskcli",
]
for _c in _candidates:
    pkg = _c / "playlistcli"
    if (pkg / "__init__.py").exists() and (pkg / "fileio.py").exists():
        sys.path.insert(0, str(_c))
        print("Использую src:", _c)
        break
else:
    raise RuntimeError(f"playlistcli с fileio.py не найден. Проверены: {_candidates}")

from playlistcli.factories import create_genre_filter, create_duration_filter
from playlistcli.pipeline import MusicPipeline
from playlistcli.fileio import load_data

data = load_data(Path("data/tracks.json"))
pipeline = MusicPipeline([create_genre_filter("rock"), create_duration_filter(200)])

pr = cProfile.Profile()
pr.enable()
for _ in range(1000):
    pipeline.process(data)
pr.disable()

s = StringIO()
pstats.Stats(pr, stream=s).sort_stats("cumulative").print_stats(15)
print(s.getvalue())