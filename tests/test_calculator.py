import pytest
from src.calculator import Calculator


class TestCalculator:
    @pytest.fixture
    def calculator(self):
        """Fixture to create a Calculator instance."""
        return Calculator()

    def test_add_two_positive_numbers(self, calculator):
        """Test adding two positive numbers."""
        result = calculator.add(2, 3)
        assert result == 5

    def test_add_negative_numbers(self, calculator):
        """Test adding negative numbers."""
        result = calculator.add(-2, -3)
        assert result == -5

    @pytest.mark.parametrize("a, b, expected", [
        (2, 3, 5),
        (-2, -3, -5),
        (0, 5, 5),
        (2.5, 1.5, 4.0),
    ])
    def test_add_parametrized(self, calculator, a, b, expected):
        """Test addition with multiple parameter sets."""
        assert calculator.add(a, b) == expected

    @pytest.mark.parametrize("a, b, expected", [
        (5, 3, 2),
        (10, 7, 3),
        (-2, -5, 3),
        (0, 5, -5),
    ])
    def test_subtract_parametrized(self, calculator, a, b, expected):
        """Test subtraction with multiple parameter sets."""
        assert calculator.subtract(a, b) == expected

    def test_divide_by_zero_raises_exception(self, calculator):
        """Test that dividing by zero raises an exception."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calculator.divide(10, 0)

    def test_multiply_by_zero(self, calculator):
        # Arrange
        a, b = 7, 0
        # Act
        result = calculator.multiply(a, b)
        # Assert
        assert result == 0