"""
Módulo de utilitários gerais da biblioteca lib-dayvid.

Este módulo contém funções utilitárias de uso geral que podem ser
úteis em diversos contextos de desenvolvimento.
"""

import random
import string
from typing import Union, List, Any


def safe_divide(a: Union[int, float], b: Union[int, float]) -> Union[float, None]:
    """
    Realiza divisão segura, retornando None se o divisor for zero.
    
    Args:
        a: Dividendo
        b: Divisor
        
    Returns:
        Resultado da divisão ou None se b for zero
        
    Examples:
        >>> safe_divide(10, 2)
        5.0
        >>> safe_divide(10, 0)
        None
    """
    if b == 0:
        return None
    return a / b


def is_even(number: int) -> bool:
    """
    Verifica se um número é par.
    
    Args:
        number: Número inteiro a ser verificado
        
    Returns:
        True se o número for par, False caso contrário
        
    Examples:
        >>> is_even(4)
        True
        >>> is_even(7)
        False
    """
    return number % 2 == 0


def is_odd(number: int) -> bool:
    """
    Verifica se um número é ímpar.
    
    Args:
        number: Número inteiro a ser verificado
        
    Returns:
        True se o número for ímpar, False caso contrário
        
    Examples:
        >>> is_odd(7)
        True
        >>> is_odd(4)
        False
    """
    return number % 2 != 0


def generate_random_string(length: int = 10, include_symbols: bool = False) -> str:
    """
    Gera uma string aleatória com o comprimento especificado.
    
    Args:
        length: Comprimento da string (padrão: 10)
        include_symbols: Se deve incluir símbolos especiais (padrão: False)
        
    Returns:
        String aleatória gerada
        
    Examples:
        >>> len(generate_random_string(5))
        5
        >>> generate_random_string(3, include_symbols=True)
        'A1@'
    """
    characters = string.ascii_letters + string.digits
    if include_symbols:
        characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    return ''.join(random.choice(characters) for _ in range(length))


def calculate_fibonacci(n: int) -> List[int]:
    """
    Calcula a sequência de Fibonacci até o n-ésimo termo.
    
    Args:
        n: Número de termos da sequência
        
    Returns:
        Lista com os n primeiros termos da sequência de Fibonacci
        
    Examples:
        >>> calculate_fibonacci(5)
        [0, 1, 1, 2, 3]
        >>> calculate_fibonacci(1)
        [0]
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        fib_sequence.append(fib_sequence[i-1] + fib_sequence[i-2])
    
    return fib_sequence


def chunk_list(lst: List[Any], chunk_size: int) -> List[List[Any]]:
    """
    Divide uma lista em pedaços menores de tamanho especificado.
    
    Args:
        lst: Lista a ser dividida
        chunk_size: Tamanho de cada pedaço
        
    Returns:
        Lista de listas contendo os pedaços
        
    Examples:
        >>> chunk_list([1, 2, 3, 4, 5], 2)
        [[1, 2], [3, 4], [5]]
    """
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]


def reverse_string(text: str) -> str:
    """
    Inverte uma string.
    
    Args:
        text: String a ser invertida
        
    Returns:
        String invertida
        
    Examples:
        >>> reverse_string("hello")
        'olleh'
    """
    return text[::-1]


def count_vowels(text: str) -> int:
    """
    Conta o número de vogais em uma string.
    
    Args:
        text: String a ser analisada
        
    Returns:
        Número de vogais encontradas
        
    Examples:
        >>> count_vowels("hello world")
        3
    """
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)
