"""Сравнение времени режимов process / analyze / stats (ЛР №11, Этап 3.3)."""
import timeit
import sys
from pathlib import Path
from types import SimpleNamespace

_here = Path(__file__).resolve().parent

# Добавляем src и taskcli в sys.path (как в main.py / profile_run.py)
for _c in [_here / "taskcli" / "src", _here / "src", _here.parent / "src"]:
    if (_c / "playlistcli" / "fileio.py").exists():
        sys.path.insert(0, str(_c))
        break
sys.path.insert(0, str(_here / "taskcli"))   # чтобы import main работал

import main as cli
from playlistcli.fileio import load_data

data = load_data(Path("data/tracks.json"))
args = SimpleNamespace(genre="rock", max_duration=None, min_bpm=None, max_bpm=None)

for name, fn in [
    ("process", lambda: cli.mode_process(data, args)),
    ("analyze", lambda: cli.mode_analyze(data, args)),
    ("stats",   lambda: cli.mode_stats(data, args)),
]:
    t = timeit.timeit(fn, number=1000)
    print(f"{name}: {t:.4f} сек / 1000 вызовов")