"""
Módulo de formatadores da biblioteca lib-dayvid.

Este módulo contém funções para formatação de dados comuns,
especialmente formatos brasileiros como moeda, CPF, CNPJ, telefone, etc.
"""

import re
from typing import Union


def format_currency(value: Union[int, float], currency: str = "BRL") -> str:
    """
    Formata um valor numérico como moeda.
    
    Args:
        value: Valor a ser formatado
        currency: Código da moeda (padrão: BRL)
        
    Returns:
        String formatada como moeda
        
    Examples:
        >>> format_currency(1234.56)
        'R$ 1.234,56'
        >>> format_currency(1000, "USD")
        'USD 1.000,00'
    """
    if currency == "BRL":
        return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    else:
        return f"{currency} {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def format_phone(phone: str) -> str:
    """
    Formata um número de telefone no padrão brasileiro.
    
    Args:
        phone: Número de telefone (com ou sem formatação)
        
    Returns:
        Telefone formatado como (XX) XXXXX-XXXX ou (XX) XXXX-XXXX
        
    Examples:
        >>> format_phone("11999999999")
        '(11) 99999-9999'
        >>> format_phone("1133334444")
        '(11) 3333-4444'
    """
    # Remove caracteres não numéricos
    phone = re.sub(r'[^0-9]', '', phone)
    
    if len(phone) == 11:
        return f"({phone[:2]}) {phone[2:7]}-{phone[7:]}"
    elif len(phone) == 10:
        return f"({phone[:2]}) {phone[2:6]}-{phone[6:]}"
    else:
        return phone


def format_cpf(cpf: str) -> str:
    """
    Formata um CPF no padrão XXX.XXX.XXX-XX.
    
    Args:
        cpf: CPF (com ou sem formatação)
        
    Returns:
        CPF formatado
        
    Examples:
        >>> format_cpf("12345678909")
        '123.456.789-09'
    """
    # Remove caracteres não numéricos
    cpf = re.sub(r'[^0-9]', '', cpf)
    
    if len(cpf) == 11:
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
    else:
        return cpf


def format_cnpj(cnpj: str) -> str:
    """
    Formata um CNPJ no padrão XX.XXX.XXX/XXXX-XX.
    
    Args:
        cnpj: CNPJ (com ou sem formatação)
        
    Returns:
        CNPJ formatado
        
    Examples:
        >>> format_cnpj("12345678000195")
        '12.345.678/0001-95'
    """
    # Remove caracteres não numéricos
    cnpj = re.sub(r'[^0-9]', '', cnpj)
    
    if len(cnpj) == 14:
        return f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}"
    else:
        return cnpj


def format_cep(cep: str) -> str:
    """
    Formata um CEP no padrão XXXXX-XXX.
    
    Args:
        cep: CEP (com ou sem formatação)
        
    Returns:
        CEP formatado
        
    Examples:
        >>> format_cep("01234567")
        '01234-567'
    """
    # Remove caracteres não numéricos
    cep = re.sub(r'[^0-9]', '', cep)
    
    if len(cep) == 8:
        return f"{cep[:5]}-{cep[5:]}"
    else:
        return cep


def format_percentage(value: Union[int, float], decimals: int = 2) -> str:
    """
    Formata um valor como porcentagem.
    
    Args:
        value: Valor a ser formatado (0.1 = 10%)
        decimals: Número de casas decimais
        
    Returns:
        String formatada como porcentagem
        
    Examples:
        >>> format_percentage(0.1234)
        '12.34%'
        >>> format_percentage(0.5, 0)
        '50%'
    """
    return f"{value * 100:.{decimals}f}%"


def format_number(value: Union[int, float], decimals: int = 2) -> str:
    """
    Formata um número com separadores de milhares.
    
    Args:
        value: Valor a ser formatado
        decimals: Número de casas decimais
        
    Returns:
        String formatada com separadores
        
    Examples:
        >>> format_number(1234567.89)
        '1.234.567,89'
        >>> format_number(1000, 0)
        '1.000'
    """
    return f"{value:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def format_file_size(size_bytes: int) -> str:
    """
    Formata um tamanho de arquivo em bytes para formato legível.
    
    Args:
        size_bytes: Tamanho em bytes
        
    Returns:
        String formatada (ex: "1.5 MB")
        
    Examples:
        >>> format_file_size(1024)
        '1.0 KB'
        >>> format_file_size(1048576)
        '1.0 MB'
    """
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB", "PB"]
    i = 0
    size = float(size_bytes)
    
    while size >= 1024.0 and i < len(size_names) - 1:
        size /= 1024.0
        i += 1
    
    return f"{size:.1f} {size_names[i]}"


def format_duration(seconds: Union[int, float]) -> str:
    """
    Formata uma duração em segundos para formato legível.
    
    Args:
        seconds: Duração em segundos
        
    Returns:
        String formatada (ex: "1h 30m 45s")
        
    Examples:
        >>> format_duration(3661)
        '1h 1m 1s'
        >>> format_duration(90)
        '1m 30s'
    """
    if seconds < 60:
        return f"{int(seconds)}s"
    
    minutes = int(seconds // 60)
    remaining_seconds = int(seconds % 60)
    
    if minutes < 60:
        if remaining_seconds == 0:
            return f"{minutes}m"
        return f"{minutes}m {remaining_seconds}s"
    
    hours = int(minutes // 60)
    remaining_minutes = int(minutes % 60)
    
    if remaining_minutes == 0 and remaining_seconds == 0:
        return f"{hours}h"
    elif remaining_seconds == 0:
        return f"{hours}h {remaining_minutes}m"
    else:
        return f"{hours}h {remaining_minutes}m {remaining_seconds}s"
