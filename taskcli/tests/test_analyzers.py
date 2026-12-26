"""Тесты класса-анализатора Playlist (ЛР №12, Часть 3)."""
from playlistcli.analyzers import Playlist
from playlistcli.factories import create_genre_filter


def test_playlist_len_returns_track_count(tracks):
    pl = Playlist(tracks)
    assert len(pl) == 5


def test_playlist_call_applies_filter_and_updates_history(tracks):
    pl = Playlist(tracks)
    pl(create_genre_filter("rock"))
    assert len(pl) == 3
    assert pl.history() == ["genre_filter"]


def test_playlist_history_is_a_copy(tracks):
    pl = Playlist(tracks)
    pl(create_genre_filter("rock"))
    h = pl.history()
    h.append("hack")
    assert pl.history() == ["genre_filter"]


def test_playlist_str_is_human_readable(tracks):
    pl = Playlist(tracks)
    text = str(pl)
    assert "Numb" in text
    assert "0x" not in text  # не адрес в памяти
