import functools
attempts_state = {'n':0}
def create_genre_filter(genre:str):
    """ Фильтр жанров  """
    def genre_filter(track: dict) -> bool:
        return track.get('genre')==genre
    return genre_filter

def create_duration_filter(max_seconds:int):
    """ фильтр по длительности"""
    def duration_filter(track: dict) -> bool:
        return track.get('duration', 0) <= max_seconds
    return duration_filter

def create_bpm_filter(min_bpm:int, max_bpm:int):
    """ фильтр по бпм"""
    def bpm_filter(track: dict):
        bpm = track.get('bpm',0)
        return min_bpm <= bpm <=max_bpm
    return bpm_filter

def create_pipeline(filters:list):
    """ фильтр трека по всем вышеперечисленным характеристикам """
    def pipeline(tracks:list) -> list:
        result = tracks
        for f in filters:
            result = [track for track in result if f(track)]
        return result
    return pipeline
