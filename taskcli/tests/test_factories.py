import unittest
from playlistcli.factories import (create_genre_filter, create_bpm_filter, create_pipeline, create_duration_filter)
from tests.fixtures import Tracks


class TestGenreFilter(unittest.TestCase):
    def test_matches_genre(self):
        f = create_genre_filter('rock')
        self.assertTrue(f({'genre':'rock'}))
        self.assertFalse(f({'genre':'pop'}))

    def test_missing_genre(self):
        f = create_genre_filter('rock')
        self.assertFalse(f({}))

class TestDurationFilter(unittest.TestCase):
    def test_within_limit(self):
        f = create_duration_filter(250)
        self.assertTrue(f({'duration':250}))
        self.assertTrue(f({'duration':150}))
        self.assertFalse(f({'duration': 251}))

    def test_missing_duration_default_to_zero(self):
        f = create_duration_filter(100)
        self.assertTrue(f({}))

class TestBpmFilter(unittest.TestCase):
    def test_in_range(self):
        f = create_bpm_filter(90,120)
        self.assertTrue(f({'bpm': 90}))
        self.assertTrue(f({'bpm': 120}))
        self.assertTrue(f({'bpm': 100}))
        self.assertFalse(f({'bpm': 121}))
        self.assertFalse(f({'bpm': 89}))
    def test_missing_bpm_defaults_to_zero(self):
        f = create_bpm_filter(1,200)
        self.assertFalse(f({}))

class TestPipeline(unittest.TestCase):
    def test_combines_filter(self):
        p = create_pipeline([
            create_genre_filter('rock'),
            create_duration_filter(120)
        ])
        result = p(Tracks)
        titles = [t['title'] for t in result]
        self.assertEqual(titles,['Numb'])

    def test_empty_input(self):
        p = create_pipeline([create_genre_filter('rock')])
        self.assertEqual(p([]), [])

    def test_no_filters_returns_all(self):
        p  = create_pipeline([])
        self.assertEqual(p(Tracks), Tracks)
