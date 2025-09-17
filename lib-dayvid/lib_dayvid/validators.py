"""
Módulo de validadores da biblioteca lib-dayvid.

Este módulo contém funções para validação de dados comuns,
especialmente formatos brasileiros como CPF, CNPJ, telefone, etc.
"""

import re
from typing import Union


def is_valid_email(email: str) -> bool:
    """
    Valida se um endereço de email está em formato válido.
    
    Args:
        email: Endereço de email a ser validado
        
    Returns:
        True se o email for válido, False caso contrário
        
    Examples:
        >>> is_valid_email("user@example.com")
        True
        >>> is_valid_email("invalid-email")
        False
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def is_valid_cpf(cpf: str) -> bool:
    """
    Valida se um CPF está em formato válido.
    
    Args:
        cpf: CPF a ser validado (com ou sem formatação)
        
    Returns:
        True se o CPF for válido, False caso contrário
        
    Examples:
        >>> is_valid_cpf("123.456.789-09")
        False  # CPF inválido
        >>> is_valid_cpf("11144477735")
        True   # CPF válido
    """
    # Remove caracteres não numéricos
    cpf = re.sub(r'[^0-9]', '', cpf)
    
    # Verifica se tem 11 dígitos
    if len(cpf) != 11:
        return False
    
    # Verifica se todos os dígitos são iguais
    if cpf == cpf[0] * 11:
        return False
    
    # Calcula o primeiro dígito verificador
    sum1 = sum(int(cpf[i]) * (10 - i) for i in range(9))
    digit1 = 11 - (sum1 % 11)
    if digit1 >= 10:
        digit1 = 0
    
    # Calcula o segundo dígito verificador
    sum2 = sum(int(cpf[i]) * (11 - i) for i in range(10))
    digit2 = 11 - (sum2 % 11)
    if digit2 >= 10:
        digit2 = 0
    
    # Verifica se os dígitos verificadores estão corretos
    return int(cpf[9]) == digit1 and int(cpf[10]) == digit2


def is_valid_cnpj(cnpj: str) -> bool:
    """
    Valida se um CNPJ está em formato válido.
    
    Args:
        cnpj: CNPJ a ser validado (com ou sem formatação)
        
    Returns:
        True se o CNPJ for válido, False caso contrário
        
    Examples:
        >>> is_valid_cnpj("11.444.777/0001-61")
        True   # CNPJ válido
        >>> is_valid_cnpj("12345678901234")
        False  # CNPJ inválido
    """
    # Remove caracteres não numéricos
    cnpj = re.sub(r'[^0-9]', '', cnpj)
    
    # Verifica se tem 14 dígitos
    if len(cnpj) != 14:
        return False
    
    # Verifica se todos os dígitos são iguais
    if cnpj == cnpj[0] * 14:
        return False
    
    # Calcula o primeiro dígito verificador
    weights1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    sum1 = sum(int(cnpj[i]) * weights1[i] for i in range(12))
    digit1 = 11 - (sum1 % 11)
    if digit1 >= 10:
        digit1 = 0
    
    # Calcula o segundo dígito verificador
    weights2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    sum2 = sum(int(cnpj[i]) * weights2[i] for i in range(13))
    digit2 = 11 - (sum2 % 11)
    if digit2 >= 10:
        digit2 = 0
    
    # Verifica se os dígitos verificadores estão corretos
    return int(cnpj[12]) == digit1 and int(cnpj[13]) == digit2


def is_valid_phone(phone: str) -> bool:
    """
    Valida se um número de telefone está em formato válido.
    
    Args:
        phone: Número de telefone a ser validado
        
    Returns:
        True se o telefone for válido, False caso contrário
        
    Examples:
        >>> is_valid_phone("(11) 99999-9999")
        True
        >>> is_valid_phone("11999999999")
        True
        >>> is_valid_phone("123")
        False
    """
    # Remove caracteres não numéricos
    phone = re.sub(r'[^0-9]', '', phone)
    
    # Verifica se tem 10 ou 11 dígitos (com DDD)
    return len(phone) in [10, 11] and phone[0] != '0'


def is_valid_cep(cep: str) -> bool:
    """
    Valida se um CEP está em formato válido.
    
    Args:
        cep: CEP a ser validado (com ou sem formatação)
        
    Returns:
        True se o CEP for válido, False caso contrário
        
    Examples:
        >>> is_valid_cep("01234-567")
        True
        >>> is_valid_cep("01234567")
        True
        >>> is_valid_cep("123")
        False
    """
    # Remove caracteres não numéricos
    cep = re.sub(r'[^0-9]', '', cep)
    
    # Verifica se tem 8 dígitos
    return len(cep) == 8


def is_valid_url(url: str) -> bool:
    """
    Valida se uma URL está em formato válido.
    
    Args:
        url: URL a ser validada
        
    Returns:
        True se a URL for válida, False caso contrário
        
    Examples:
        >>> is_valid_url("https://www.example.com")
        True
        >>> is_valid_url("not-a-url")
        False
    """
    pattern = r'^https?://(?:[-\w.])+(?:\:[0-9]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:\#(?:[\w.])*)?)?$'
    return bool(re.match(pattern, url))


def is_valid_date(date_str: str, format_str: str = "%d/%m/%Y") -> bool:
    """
    Valida se uma string representa uma data válida.
    
    Args:
        date_str: String da data a ser validada
        format_str: Formato da data (padrão: DD/MM/YYYY)
        
    Returns:
        True se a data for válida, False caso contrário
        
    Examples:
        >>> is_valid_date("31/12/2023")
        True
        >>> is_valid_date("32/12/2023")
        False
    """
    try:
        from datetime import datetime
        datetime.strptime(date_str, format_str)
        return True
    except ValueError:
        return False
