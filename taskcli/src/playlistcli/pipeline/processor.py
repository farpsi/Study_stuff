import logging
logger = logging.getLogger("playlistcli")
class MusicPipeline():
    def __init__(self, filters:list):
        self._filters = list(filters)
        logger.debug("MusicPipeline создан с %d фильтрами", len(self._filters))

    def process(self, tracks:list) -> list:
        logger.debug(
            "Конвейер: старт, треков на входе: %d, фильтров: %d",
            len(tracks), len(self._filters),
        )
        current = list(tracks)
        for i, f in enumerate(self._filters, start=1):
            name = getattr(f, "__name__", f"filter_{i}")
            before = len(current)
            current = [t for t in current if f(t)]
            after = len(current)
            preview = [t.get("title", "?") for t in current[:5]]
            logger.debug(
                "Шаг %d/%d [%s]: %d → %d (отсеяно %d), осталось: %s%s",
                i, len(self._filters), name, before, after, before - after,
                preview, "..." if after > 5 else "",
            )
        logger.debug("Конвейер: финиш, треков на выходе: %d", len(current))
        return current

    def __len__(self):
        return len(self._filters)

    def __iter__(self):
        return iter(self._filters)