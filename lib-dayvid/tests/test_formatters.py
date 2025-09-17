"""
Testes para o módulo formatters da biblioteca lib-dayvid.
"""

import pytest
from lib_dayvid.formatters import (
    format_currency,
    format_phone,
    format_cpf,
    format_cnpj,
    format_cep,
    format_percentage,
    format_number,
    format_file_size,
    format_duration
)


class TestFormatCurrency:
    """Testes para a função format_currency."""
    
    def test_brl_currency(self):
        assert format_currency(1234.56) == "R$ 1.234,56"
        assert format_currency(1000) == "R$ 1.000,00"
        assert format_currency(0) == "R$ 0,00"
    
    def test_other_currencies(self):
        assert format_currency(1000, "USD") == "USD 1.000,00"
        assert format_currency(500.75, "EUR") == "EUR 500,75"


class TestFormatPhone:
    """Testes para a função format_phone."""
    
    def test_11_digit_phone(self):
        assert format_phone("11999999999") == "(11) 99999-9999"
        assert format_phone("(11) 99999-9999") == "(11) 99999-9999"
    
    def test_10_digit_phone(self):
        assert format_phone("1133334444") == "(11) 3333-4444"
        assert format_phone("(11) 3333-4444") == "(11) 3333-4444"
    
    def test_invalid_length(self):
        assert format_phone("123") == "123"  # Retorna como está se inválido


class TestFormatCpf:
    """Testes para a função format_cpf."""
    
    def test_format_cpf(self):
        assert format_cpf("12345678909") == "123.456.789-09"
        assert format_cpf("123.456.789-09") == "123.456.789-09"
    
    def test_invalid_length(self):
        assert format_cpf("123456789") == "123456789"  # Retorna como está se inválido


class TestFormatCnpj:
    """Testes para a função format_cnpj."""
    
    def test_format_cnpj(self):
        assert format_cnpj("12345678000195") == "12.345.678/0001-95"
        assert format_cnpj("12.345.678/0001-95") == "12.345.678/0001-95"
    
    def test_invalid_length(self):
        assert format_cnpj("123456789") == "123456789"  # Retorna como está se inválido


class TestFormatCep:
    """Testes para a função format_cep."""
    
    def test_format_cep(self):
        assert format_cep("01234567") == "01234-567"
        assert format_cep("01234-567") == "01234-567"
    
    def test_invalid_length(self):
        assert format_cep("123") == "123"  # Retorna como está se inválido


class TestFormatPercentage:
    """Testes para a função format_percentage."""
    
    def test_default_decimals(self):
        assert format_percentage(0.1234) == "12.34%"
        assert format_percentage(0.5) == "50.00%"
        assert format_percentage(1.0) == "100.00%"
    
    def test_custom_decimals(self):
        assert format_percentage(0.1234, 1) == "12.3%"
        assert format_percentage(0.5, 0) == "50%"


class TestFormatNumber:
    """Testes para a função format_number."""
    
    def test_default_decimals(self):
        assert format_number(1234567.89) == "1.234.567,89"
        assert format_number(1000) == "1.000,00"
    
    def test_custom_decimals(self):
        assert format_number(1234567.89, 1) == "1.234.567,9"
        assert format_number(1000, 0) == "1.000"


class TestFormatFileSize:
    """Testes para a função format_file_size."""
    
    def test_bytes(self):
        assert format_file_size(0) == "0 B"
        assert format_file_size(500) == "500.0 B"
    
    def test_kilobytes(self):
        assert format_file_size(1024) == "1.0 KB"
        assert format_file_size(1536) == "1.5 KB"
    
    def test_megabytes(self):
        assert format_file_size(1048576) == "1.0 MB"
        assert format_file_size(1572864) == "1.5 MB"
    
    def test_gigabytes(self):
        assert format_file_size(1073741824) == "1.0 GB"


class TestFormatDuration:
    """Testes para a função format_duration."""
    
    def test_seconds_only(self):
        assert format_duration(30) == "30s"
        assert format_duration(59) == "59s"
    
    def test_minutes_and_seconds(self):
        assert format_duration(60) == "1m"
        assert format_duration(90) == "1m 30s"
        assert format_duration(120) == "2m"
    
    def test_hours_minutes_seconds(self):
        assert format_duration(3661) == "1h 1m 1s"
        assert format_duration(3600) == "1h"
        assert format_duration(3720) == "1h 2m"
