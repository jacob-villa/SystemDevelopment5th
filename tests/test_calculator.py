"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # TODO: Implement
        calc = Calculator()
        a = 5
        b = 3
        expected = 2

        result = calc.subtract(a, b)

        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # TODO: Implement
        calc = Calculator()
        a = 5
        b = 3
        expected = 15

        result = calc.multiply(a, b)

        assert result == expected

    @pytest.mark.parametrize(
        ("a", "b"),
        [
            (1000001, 5),
            (5, -1000001),
        ],
    )
    def test_multiply_rejects_invalid_operands(self, a, b):
        """Test that every multiply operand is validated."""
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.multiply(a, b)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # TODO: Implement
        calc = Calculator()
        a = 6
        b = 3
        expected = 2

        result = calc.divide(a, b)

        assert result == expected

    def test_divide_by_zero(self):
        """Test dividing by zero raises ValueError."""
        calc = Calculator()
        a = 5
        b = 0

        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(a, b)

    @pytest.mark.parametrize(
        ("a", "b"),
        [
            (1000001, 5),
            (5, -1000001),
        ],
    )
    def test_divide_rejects_invalid_operands(self, a, b):
        """Test that every divide operand is validated."""
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.divide(a, b)


class TestInvalidInput:
    """Tests for invalid input handling."""
    # Values outside range must raise InvalidInputException

    def test_above_valid_input(self):
        """Test with values above valid input."""
        calc = Calculator()
        a = 1000001  # Example of above valid input
        b = 5

        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_below_valid_input(self):
        """Test with values below valid input."""
        calc = Calculator()
        a = -1000001  # Example of below valid input
        b = 5

        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    @pytest.mark.parametrize("boundary", [Calculator.MIN_VALUE, Calculator.MAX_VALUE])
    def test_valid_boundary_values_are_not_rejected(self, boundary):
        """Test that both inclusive boundaries remain valid."""
        calc = Calculator()

        assert calc.add(boundary, 0) == boundary

    @pytest.mark.parametrize("boundary", [1000001, -1000001])
    def test_values_outside_inclusive_boundaries_are_rejected(self, boundary):
        """Test values immediately outside the valid range."""
        calc = Calculator()

        with pytest.raises(InvalidInputException):
            calc.add(boundary, 0)

    def test_invalid_input_exception_contains_value_and_range(self):
        """Test the InvalidInputException message."""
        calc = Calculator()

        with pytest.raises(
            InvalidInputException,
            match=r"^Value 1000001 is outside the valid range \(-1000000 to 1000000\)\.$",
        ):
            calc.add(1000001, 0)
    