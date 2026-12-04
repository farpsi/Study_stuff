import functools
import time

def log_calls(func):
    """ информация о каждом вызове функции """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_repr = [repr(a) for a in args]
        kwargs_repr = [f'{k} =  {v!r}' for k,v in kwargs.items()]
        signature = ', '.join(args_repr + kwargs_repr)
        print(f'[LOG] Вызов {func.__name__}({signature})')
        try:
            result = func(*args, **kwargs)
        except Exception as e:
            print(f'[LOG] {func.__name__} выбросил {type(e).__name__}: {e}')
            raise
        print(f'[LOG] {func.__name__} -> {result!r}')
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
                    print(f'[RETRY] {func.__name__}: попытка {attempt}/{times}'
                          f' провалилась ({type(e).__name__}: {e})')
                    if attempt < times:
                        time.sleep(0.05)
            raise last_exc
        return wrapper
    return decorator
