def make_bold(func):
    """Оборачивает результат функции в HTML-тег <b>."""

    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"

    return wrapper


@make_bold
def get_text():
    return "Hello, World!"


print(get_text())