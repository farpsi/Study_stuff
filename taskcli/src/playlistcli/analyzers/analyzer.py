class Playlist():
    def __init__(self, tracks: list):
        self._tracks = list(tracks)
        self._history = []

    def __call__(self, filter_func):
        self._tracks = [t for t in self._tracks if filter_func(t)]
        name = getattr(filter_func, "__name__", repr(filter_func))
        self._history.append(name)
        return self

    def __len__(self):
        return len(self._tracks)

    def __str__(self):
        if not self._tracks:
            return 'Плейлист пуст'
        lines = [f'Плейлист ({len(self._tracks)} треков):']
        for t in self._tracks[:3]:
            lines.append(f' - {t.get("title", "?")}'
                         f'[{t.get("genre", "?")},'
                         f'{t.get("duration", "?")} с,'
                         f'{t.get("bpm", "?")} bpm]')
        if len(self._tracks)>3:
            lines.append(f' ... и ещё {len(self._tracks) - 3} треков')
        return '\n'.join(lines)
    def history(self):
        return list(self._history)

    @property
    def tracks(self):
        return list(self._tracks)