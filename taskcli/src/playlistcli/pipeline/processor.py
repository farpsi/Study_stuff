class MusicPipeline():
    def __init__(self, filters:list):
        self._filters = list(filters)

    def process(self, tracks:list) -> list:
        print(f'\n [PIPELINE] Начало плейлиста из {len(tracks)} треков'
              f' всего фильтров:{len(self._filters)}')
        current = list(tracks)
        for i, f in enumerate (self._filters, 1):
            name = getattr(f, '__name__', f'filter_{i}')
            before = len(current)
            current = [t for t in current if f(t)] #записываем только отфильтрованные значения в список
            after = len(current)
            titles = [t.get('title', '?') for t in current] #выводим названия отфильтрованных значений 
            print(f'Шаг {i}: {name} ({before} -> {after})'
                  f'осталось: {titles}')
        print (f'[PIPELINE] Готово: {len(current)} треков')
        return current 

    def __len__(self):
        return len(self._filters)

    def __iter__(self):
        return iter(self._filters)