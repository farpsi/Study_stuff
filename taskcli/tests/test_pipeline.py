import io
import unittest
from contextlib import redirect_stdout

from playlistcli.pipeline import MusicPipeline
from playlistcli.factories import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
)
from tests.fixtures import Tracks


class TestMusicPipeline(unittest.TestCase):
    def test_len(self):
        p = MusicPipeline([create_genre_filter("rock")])
        self.assertEqual(len(p), 1)

    def test_iter(self):
        f1 = create_genre_filter("rock")
        f2 = create_duration_filter(220)
        p = MusicPipeline([f1, f2])
        self.assertEqual(list(iter(p)), [f1, f2])

    def test_process_filters_sequentially(self):
        p = MusicPipeline([
            create_genre_filter("rock"),
            create_duration_filter(220),
        ])
        with redirect_stdout(io.StringIO()):
            result = p.process(Tracks)
        self.assertEqual([t["title"] for t in result], ["Numb"])

    def test_process_empty(self):
        p = MusicPipeline([create_genre_filter("rock")])
        with redirect_stdout(io.StringIO()):
            result = p.process([])
        self.assertEqual(result, [])

    def test_process_no_filters_returns_all(self):
        p = MusicPipeline([])
        with redirect_stdout(io.StringIO()):
            result = p.process(Tracks)
        self.assertEqual(result, Tracks)
