def parse_number(value: str) -> float:
    if not value or not value.strip():
        raise ValueError("Введено недопустимое значение")
    s = value.strip().replace(',', '.')

    try:
        number = float(s)
    except ValueError:
        raise ValueError("Введено недопустимое значение")
    if number < 0:
        raise ValueError("Сторона должна быть положительным числом")
    if number == 0:
        raise ValueError("Сторона не может быть равна нулю")
    if number > 10000:
        raise ValueError("Слишком большое значение стороны")
    return number


def rectangle_area(width: str, height: str) -> float:
    w = parse_number(width)
    h = parse_number(height)

    return w * h
