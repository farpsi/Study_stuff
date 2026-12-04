import unittest
from playlistcli.analyzers import Playlist
from playlistcli.factories import create_genre_filter, create_duration_filter
from tests.fixtures import Tracks


class TestPlaylist(unittest.TestCase):
    def test_initial_len(self):
        pl = Playlist(Tracks)
        self.assertEqual(len(pl), 4)

    def test_call_filters_and_returns_self(self):
        pl = Playlist(Tracks)
        result = pl(create_genre_filter("rock"))
        self.assertIs(result, pl)
        self.assertEqual(len(pl), 2)

    def test_chaining(self):
        pl = Playlist(Tracks)
        pl(create_genre_filter("rock"))(create_duration_filter(220))
        self.assertEqual(len(pl), 1)
        self.assertEqual(pl.tracks[0]["title"], "Numb")

    def test_history(self):
        pl = Playlist(Tracks)
        pl(create_genre_filter("rock"))
        pl(create_duration_filter(220))
        history = pl.history()
        self.assertEqual(len(history), 2)
        self.assertIn("genre_filter", history[0])
        self.assertIn("duration_filter", history[1])

    def test_tracks_property_returns_copy(self):
        pl = Playlist(Tracks)
        got = pl.tracks
        got.append({"title": "X"})
        self.assertEqual(len(pl), 4)

    def test_empty_playlist_str(self):
        pl = Playlist([])
        self.assertIn("пуст", str(pl).lower())

    def test_str_shows_tracks(self):
        pl = Playlist(Tracks)
        s = str(pl)
        self.assertIn("Плейлист", s)
        self.assertIn("4", s)