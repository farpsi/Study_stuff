"""Общие фикстуры и настройка sys.path для тестов (ЛР №12, Closure_5)."""
import sys
from pathlib import Path

import pytest

# taskcli/src в sys.path (conftest.py лежит в taskcli/tests/)
_SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(_SRC))


@pytest.fixture
def tracks():
    return [
        {"title": "Numb",       "genre": "rock", "duration": 185, "bpm": 110},
        {"title": "In the end", "genre": "rock", "duration": 217, "bpm": 105},
        {"title": "Somebody",   "genre": "pop",  "duration": 245, "bpm": 128},
        {"title": "Ток",        "genre": "pop",  "duration": 173, "bpm": 120},
        {"title": "Beliver",    "genre": "rock", "duration": 203, "bpm": 98},
    ]


@pytest.fixture
def empty_tracks():
    return []


@pytest.fixture
def one_track():
    return [{"title": "Один", "genre": "rock", "duration": 100, "bpm": 100}]