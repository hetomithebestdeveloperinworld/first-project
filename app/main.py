from geometry.rectangle_area import rectangle_area


def main():
    # Примеры вызова функции с разными параметрами
    test_cases = [
        ("3", "5"),
        ("2.5", "4.0"),
        ("3,5", "2"),
        ("10", "7.5"),
    ]
    print("Вычисление площади прямоугольника:")
    print("=" * 40)

    for i, (width, height) in enumerate(test_cases, 1):
        try:
            area = rectangle_area(width, height)
            print(f"{i}. Ширина: {width}, Высота: {height}")
            print(f"   Площадь: {area:.2f}")
            print("-" * 40)
        except ValueError as e:
            print(f"{i}. Ошибка для width='{width}', height='{height}': {e}")
            print("-" * 40)

    error_cases = [
        ("", "5"),
        ("-3", "5"),
        ("abc", "5"),
        ("0", "5"),
        (' 3,5 ', "2"),
        ('100000', "12345"),
        (' 3.5 ', "2"),
        ('5 ', "2"),
    ]
    print("\nПримеры обработки ошибок:")
    print("=" * 40)

    for i, (width, height) in enumerate(error_cases, 1):
        try:
            area = rectangle_area(width, height)
            print(f"{i}. Ширина: {width}, Высота: {height}")
            print(f"   Площадь: {area:.2f}")
        except ValueError as e:
            print(f"{i}. width='{width}', height='{height}' -> {e}")
        print("-" * 40)


if __name__ == "__main__":
    main()
