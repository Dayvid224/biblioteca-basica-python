"""
Testes para o módulo utils da biblioteca lib-dayvid.
"""

import pytest
from lib_dayvid.utils import (
    safe_divide,
    is_even,
    is_odd,
    generate_random_string,
    calculate_fibonacci,
    chunk_list,
    reverse_string,
    count_vowels
)


class TestSafeDivide:
    """Testes para a função safe_divide."""
    
    def test_normal_division(self):
        assert safe_divide(10, 2) == 5.0
        assert safe_divide(15, 3) == 5.0
        assert safe_divide(7, 2) == 3.5
    
    def test_division_by_zero(self):
        assert safe_divide(10, 0) is None
        assert safe_divide(0, 0) is None
    
    def test_float_division(self):
        assert safe_divide(10.5, 2.5) == 4.2
        assert safe_divide(1.0, 3.0) == pytest.approx(0.3333333333333333)


class TestIsEven:
    """Testes para a função is_even."""
    
    def test_even_numbers(self):
        assert is_even(2) is True
        assert is_even(4) is True
        assert is_even(0) is True
        assert is_even(-2) is True
    
    def test_odd_numbers(self):
        assert is_even(1) is False
        assert is_even(3) is False
        assert is_even(-1) is False


class TestIsOdd:
    """Testes para a função is_odd."""
    
    def test_odd_numbers(self):
        assert is_odd(1) is True
        assert is_odd(3) is True
        assert is_odd(-1) is True
    
    def test_even_numbers(self):
        assert is_odd(2) is False
        assert is_odd(4) is False
        assert is_odd(0) is False
        assert is_odd(-2) is False


class TestGenerateRandomString:
    """Testes para a função generate_random_string."""
    
    def test_default_length(self):
        result = generate_random_string()
        assert len(result) == 10
        assert isinstance(result, str)
    
    def test_custom_length(self):
        result = generate_random_string(5)
        assert len(result) == 5
    
    def test_with_symbols(self):
        result = generate_random_string(10, include_symbols=True)
        assert len(result) == 10
        # Verifica se contém pelo menos um caractere especial
        special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        assert any(char in special_chars for char in result)


class TestCalculateFibonacci:
    """Testes para a função calculate_fibonacci."""
    
    def test_empty_sequence(self):
        assert calculate_fibonacci(0) == []
    
    def test_single_element(self):
        assert calculate_fibonacci(1) == [0]
    
    def test_two_elements(self):
        assert calculate_fibonacci(2) == [0, 1]
    
    def test_sequence(self):
        assert calculate_fibonacci(5) == [0, 1, 1, 2, 3]
        assert calculate_fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]


class TestChunkList:
    """Testes para a função chunk_list."""
    
    def test_empty_list(self):
        assert chunk_list([], 2) == []
    
    def test_single_chunk(self):
        assert chunk_list([1, 2, 3], 3) == [[1, 2, 3]]
    
    def test_multiple_chunks(self):
        assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
        assert chunk_list([1, 2, 3, 4, 5, 6], 3) == [[1, 2, 3], [4, 5, 6]]


class TestReverseString:
    """Testes para a função reverse_string."""
    
    def test_basic_reverse(self):
        assert reverse_string("hello") == "olleh"
        assert reverse_string("world") == "dlrow"
    
    def test_empty_string(self):
        assert reverse_string("") == ""
    
    def test_single_character(self):
        assert reverse_string("a") == "a"
    
    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"


class TestCountVowels:
    """Testes para a função count_vowels."""
    
    def test_basic_count(self):
        assert count_vowels("hello") == 2
        assert count_vowels("world") == 1
    
    def test_empty_string(self):
        assert count_vowels("") == 0
    
    def test_no_vowels(self):
        assert count_vowels("xyz") == 0
    
    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5
    
    def test_mixed_case(self):
        assert count_vowels("Hello World") == 3
