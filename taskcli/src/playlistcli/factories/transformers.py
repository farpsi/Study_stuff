import logging
import functools
attempts_state = {'n':0}
logger = logging.getLogger("playlistcli")

def create_genre_filter(genre:str):
    """ Фильтр жанров  """
    genre_norm = genre.strip().lower()

    def genre_filter(track: dict) -> bool:
        return track.get('genre','').strip().lower()==genre_norm
    genre_filter.__name__=f'genre_filter({genre})'
    return genre_filter

def create_duration_filter(max_seconds:int):
    """ фильтр по длительности"""
    def duration_filter(track: dict) -> bool:
        return track.get('duration', 0) <= max_seconds
    duration_filter.__name__=f'duration_filter(<={max_seconds})'
    return duration_filter

def create_bpm_filter(min_bpm:int, max_bpm:int):
    """ фильтр по бпм"""
    def bpm_filter(track: dict) -> bool:
        bpm = track.get('bpm',0)
        return min_bpm <= bpm <=max_bpm
    bpm_filter.__name__=f'bpm_filter({min_bpm}..{max_bpm})'
    return bpm_filter

def create_pipeline(filters:list):
    """ фильтр трека по всем вышеперечисленным характеристикам """
    def pipeline(tracks:list) -> list:
        result = tracks
        for f in filters:
            result = [track for track in result if f(track)]
        return result
    return pipeline
