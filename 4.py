import time


def timer(func):
    """Выводит время выполнения функции."""

    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Время выполнения функции {func.__name__}: {end - start:.4f} сек")
        return result

    return wrapper


@timer
def slow_func():
    for _ in range(1_000_000):
        pass


slow_func()