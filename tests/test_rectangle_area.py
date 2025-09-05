import pytest
from app.geometry.rectangle_area import rectangle_area


# Позитивные тесты
def test_area_positive_integers():
    # Arrange
    width = "3"
    height = "5"
    expected_result = 15
    # Act
    actual_result = rectangle_area(width, height)
    # Assert
    assert actual_result == expected_result


def test_area_with_decimal_point():
    # Arrange
    width = "2.5"
    height = "4.0"
    expected_result = 10.0
    # Act
    actual_result = rectangle_area(width, height)
    # Assert
    assert actual_result == pytest.approx(expected_result)


def test_area_with_point_decimal():
    # Arrange
    width = "3,5"
    height = "2"
    expected_result = 7.0
    # Act
    actual_result = rectangle_area(width, height)
    # Assert
    assert actual_result == pytest.approx(expected_result)

    # Негативные тесты


def test_area_with_empty_string():
    # Arrange
    width = ""
    height = "5"
    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    # Assert
    assert str(exc_info.value) == "Введено недопустимое значение"


def test_area_with_negative_number():
    # Arrange
    width = "-3"
    height = "5"
    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    # Assert
    assert str(exc_info.value) == "Сторона должна быть положительным числом"


def test_area_with_zero():
    # Arrange
    width = "0"
    height = "5"
    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    # Assert
    assert str(exc_info.value) == "Сторона не может быть равна нулю"


def test_area_with_invalid_string():
    """Тест вычисления площади с нечисловой строкой"""
    # Arrange
    width = "abc"
    height = "5"
    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)
    # Assert
    assert str(exc_info.value) == "Введено недопустимое значение"


def test_area_with_whitespace():
    """Тест вычисления площади со строками с пробелами"""
    # Arrange
    width = "  3.5  "
    height = "  2  "
    expected_result = 7.0
    # Act
    actual_result = rectangle_area(width, height)
    # Assert
    assert actual_result == pytest.approx(expected_result)
