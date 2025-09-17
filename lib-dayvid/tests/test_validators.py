"""
Testes para o módulo validators da biblioteca lib-dayvid.
"""

import pytest
from lib_dayvid.validators import (
    is_valid_email,
    is_valid_cpf,
    is_valid_cnpj,
    is_valid_phone,
    is_valid_cep,
    is_valid_url,
    is_valid_date
)


class TestIsValidEmail:
    """Testes para a função is_valid_email."""
    
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("test.email@domain.co.uk") is True
        assert is_valid_email("user+tag@example.org") is True
    
    def test_invalid_emails(self):
        assert is_valid_email("invalid-email") is False
        assert is_valid_email("@example.com") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("user@.com") is False


class TestIsValidCpf:
    """Testes para a função is_valid_cpf."""
    
    def test_valid_cpfs(self):
        assert is_valid_cpf("11144477735") is True
        assert is_valid_cpf("123.456.789-09") is True  # CPF válido
        assert is_valid_cpf("000.000.000-00") is False  # Todos os dígitos iguais
    
    def test_invalid_cpfs(self):
        assert is_valid_cpf("123456789") is False  # Muito curto
        assert is_valid_cpf("123456789012") is False  # Muito longo
        assert is_valid_cpf("11111111111") is False  # Todos os dígitos iguais


class TestIsValidCnpj:
    """Testes para a função is_valid_cnpj."""
    
    def test_valid_cnpjs(self):
        assert is_valid_cnpj("11.444.777/0001-61") is True
        assert is_valid_cnpj("11444777000161") is True
    
    def test_invalid_cnpjs(self):
        assert is_valid_cnpj("12345678901234") is False  # CNPJ inválido
        assert is_valid_cnpj("11111111111111") is False  # Todos os dígitos iguais
        assert is_valid_cnpj("123456789") is False  # Muito curto


class TestIsValidPhone:
    """Testes para a função is_valid_phone."""
    
    def test_valid_phones(self):
        assert is_valid_phone("(11) 99999-9999") is True
        assert is_valid_phone("11999999999") is True
        assert is_valid_phone("(11) 3333-4444") is True
        assert is_valid_phone("1133334444") is True
    
    def test_invalid_phones(self):
        assert is_valid_phone("123") is False  # Muito curto
        assert is_valid_phone("0123456789") is False  # Começa com 0
        assert is_valid_phone("123456789012") is False  # Muito longo


class TestIsValidCep:
    """Testes para a função is_valid_cep."""
    
    def test_valid_ceps(self):
        assert is_valid_cep("01234-567") is True
        assert is_valid_cep("01234567") is True
        assert is_valid_cep("12345-678") is True
    
    def test_invalid_ceps(self):
        assert is_valid_cep("123") is False  # Muito curto
        assert is_valid_cep("123456789") is False  # Muito longo


class TestIsValidUrl:
    """Testes para a função is_valid_url."""
    
    def test_valid_urls(self):
        assert is_valid_url("https://www.example.com") is True
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://subdomain.example.com/path") is True
    
    def test_invalid_urls(self):
        assert is_valid_url("not-a-url") is False
        assert is_valid_url("ftp://example.com") is False  # Protocolo não suportado
        assert is_valid_url("") is False


class TestIsValidDate:
    """Testes para a função is_valid_date."""
    
    def test_valid_dates(self):
        assert is_valid_date("31/12/2023") is True
        assert is_valid_date("01/01/2024") is True
        assert is_valid_date("29/02/2024") is True  # Ano bissexto
    
    def test_invalid_dates(self):
        assert is_valid_date("32/12/2023") is False  # Dia inválido
        assert is_valid_date("31/13/2023") is False  # Mês inválido
        assert is_valid_date("29/02/2023") is False  # Não é ano bissexto
        assert is_valid_date("invalid-date") is False
    
    def test_custom_format(self):
        assert is_valid_date("2023-12-31", "%Y-%m-%d") is True
        assert is_valid_date("31/12/2023", "%Y-%m-%d") is False
