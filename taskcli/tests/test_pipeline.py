"""Тесты конвейера MusicPipeline (ЛР №12, Часть 3)."""
from playlistcli.pipeline import MusicPipeline
from playlistcli.factories import create_genre_filter, create_duration_filter


def test_process_applies_filters_sequentially(tracks):
    pipeline = MusicPipeline([
        create_genre_filter("rock"),
        create_duration_filter(200),
    ])
    result = pipeline.process(tracks)
    assert isinstance(result, list)
    assert all(isinstance(t, dict) for t in result)
    assert len(result) == 1
    assert result[0]["title"] == "Numb"


def test_pipeline_len_returns_filter_count():
    filters = [create_genre_filter("rock"), create_duration_filter(200)]
    assert len(MusicPipeline(filters)) == 2


def test_pipeline_iter_yields_filters():
    filters = [create_genre_filter("rock")]
    pipeline = MusicPipeline(filters)
    assert list(pipeline) == filters