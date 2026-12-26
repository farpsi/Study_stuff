import functools
import time
import logging

def log_calls(func):
    """ информация о каждом вызове функции """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_repr = [repr(a) for a in args]
        kwargs_repr = [f'{k} =  {v!r}' for k,v in kwargs.items()]
        signature = ', '.join(args_repr + kwargs_repr)
        logger.debug("Вызов %s(%s)", func.__name__, signature)
        try:
            result = func(*args, **kwargs)
        except Exception as e:
            logger.error("Ошибка в %s: %s", func.__name__, e)
            raise
        logger.debug("%s вернул: %r", func.__name__,result)
        return result
    return wrapper

def count_calls(func):
    """ Счётчик вызовов """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper

def retry(times=3):
    """ повторная попытка вызова функции """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    logger.error(f'[RETRY] {func.__name__}: попытка {attempt}/{times}'
                          f' провалилась ({type(e).__name__}: {e})')
                    if attempt < times:
                        time.sleep(0.05)
            raise last_exc
        return wrapper
    return decorator
