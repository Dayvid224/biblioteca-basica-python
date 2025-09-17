"""
lib-dayvid - Uma biblioteca Python versátil com utilitários úteis

Esta biblioteca fornece uma coleção de ferramentas e utilitários úteis
para desenvolvimento Python, incluindo funções para manipulação de dados,
validação, formatação e muito mais.
"""

__version__ = "0.1.0"
__author__ = "Dayvid"
__email__ = "dayvid@example.com"

# Importações principais
from .utils import *
from .validators import *
from .formatters import *
from .data_helpers import *

# Lista de todas as funções exportadas
__all__ = [
    # Utils
    "safe_divide",
    "is_even",
    "is_odd",
    "generate_random_string",
    "calculate_fibonacci",
    "chunk_list",
    "reverse_string",
    "count_vowels",
    
    # Validators
    "is_valid_email",
    "is_valid_cpf",
    "is_valid_cnpj",
    "is_valid_phone",
    "is_valid_cep",
    "is_valid_url",
    "is_valid_date",
    
    # Formatters
    "format_currency",
    "format_phone",
    "format_cpf",
    "format_cnpj",
    "format_cep",
    "format_percentage",
    "format_number",
    "format_file_size",
    "format_duration",
    
    # Data helpers
    "flatten_dict",
    "group_by_key",
    "remove_duplicates",
    "sort_dict_by_value",
    "merge_dicts",
    "filter_dict",
    "deep_get",
    "deep_set",
    "transpose_matrix",
]
