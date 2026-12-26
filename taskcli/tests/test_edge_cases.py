"""Граничные случаи и исключения (ЛР №12, Часть 4)."""
import pytest

from playlistcli.factories import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
)
from playlistcli.fileio import load_data


def _apply(predicate, tracks):
    return [t for t in tracks if predicate(t)]


def test_empty_data_returns_empty(empty_tracks):
    assert _apply(create_genre_filter("rock"), empty_tracks) == []
    assert _apply(create_duration_filter(100), empty_tracks) == []
    assert _apply(create_bpm_filter(60, 128), empty_tracks) == []


def test_missing_key_uses_default_not_keyerror():
    tracks = [{"title": "Без жанра"}]
    assert _apply(create_genre_filter("rock"), tracks) == []
    assert _apply(create_duration_filter(200), tracks) == tracks
    assert _apply(create_bpm_filter(0, 10**9), tracks) == tracks


def test_one_element_passes_filter(one_track):
    assert _apply(create_genre_filter("rock"), one_track) == one_track


def test_all_elements_pass_filter(tracks):
    result = _apply(create_duration_filter(1000), tracks)
    assert len(result) == len(tracks)


def test_no_elements_pass_filter(tracks):
    assert _apply(create_duration_filter(1), tracks) == []


def test_boundary_value_bpm_included(tracks):
    result = _apply(create_bpm_filter(98, 110), tracks)
    titles = {t["title"] for t in result}
    assert "Beliver" in titles
    assert "Numb" in titles


def test_load_data_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_data(tmp_path / "nope.json")


def test_load_data_invalid_json_raises(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text("{not json", encoding="utf-8")
    with pytest.raises(ValueError):
        load_data(bad)