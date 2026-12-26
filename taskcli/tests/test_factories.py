"""Тесты фабрик фильтров (ЛР №12, Часть 1)."""
import pytest

from playlistcli.factories import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
    create_pipeline,
)


def _apply(predicate, tracks):
    """Применяет предикат-фильтр к списку треков."""
    return [t for t in tracks if predicate(t)]


def test_genre_filter_leaves_only_matching_genre(tracks):
    result = _apply(create_genre_filter("rock"), tracks)
    assert len(result) == 3
    assert all(t["genre"] == "rock" for t in result)


def test_genre_filter_is_case_sensitive(tracks):
    """Фильтр сравнивает жанр строго (без нормализации)."""
    result = _apply(create_genre_filter("ROCK"), tracks)
    assert result == []          # "ROCK" != "rock"
    result = _apply(create_genre_filter("rock"), tracks)
    assert len(result) == 3


def test_genre_filter_on_empty_list_returns_empty(empty_tracks):
    assert _apply(create_genre_filter("rock"), empty_tracks) == []


def test_duration_filter_leaves_tracks_up_to_max(tracks):
    result = _apply(create_duration_filter(200), tracks)
    assert len(result) == 2
    assert all(t["duration"] <= 200 for t in result)


def test_bpm_filter_includes_boundaries(tracks):
    result = _apply(create_bpm_filter(60, 128), tracks)
    assert len(result) == 5


@pytest.mark.parametrize("genre, expected", [
    ("rock", 3), ("pop", 2), ("ambient", 0), ("jazz", 0),
])
def test_genre_filter_parametrized(genre, expected, tracks):
    assert len(_apply(create_genre_filter(genre), tracks)) == expected


@pytest.mark.parametrize("max_sec, expected", [
    (100, 0), (173, 1), (185, 2), (200, 2), (217, 4), (245, 5),
])
def test_duration_filter_parametrized(max_sec, expected, tracks):
    assert len(_apply(create_duration_filter(max_sec), tracks)) == expected


@pytest.mark.parametrize("min_bpm, max_bpm, expected", [
    (100, 120, 3), (98, 110, 3), (60, 100, 1), (128, 128, 1),
])
def test_bpm_filter_parametrized(min_bpm, max_bpm, expected, tracks):
    assert len(_apply(create_bpm_filter(min_bpm, max_bpm), tracks)) == expected


def test_pipeline_applies_filters_in_order(tracks):
    pipeline = create_pipeline([
        create_genre_filter("rock"),
        create_duration_filter(200),
    ])
    result = pipeline(tracks)
    assert len(result) == 1
    assert result[0]["title"] == "Numb"


def test_two_filters_with_different_params_are_independent(tracks):
    f1 = create_genre_filter("rock")
    f2 = create_genre_filter("pop")
    assert len(_apply(f1, tracks)) == 3
    assert len(_apply(f2, tracks)) == 2