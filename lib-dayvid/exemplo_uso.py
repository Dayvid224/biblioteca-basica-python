#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exemplo de uso da biblioteca lib-dayvid.

Este arquivo demonstra como usar as principais funcionalidades da biblioteca.
"""

# Importar a biblioteca
from lib_dayvid import *

def main():
    print("=== Exemplo de Uso da Biblioteca lib-dayvid ===\n")
    
    # 1. Utilitários Gerais
    print("1. UTILITÁRIOS GERAIS")
    print("-" * 30)
    
    # Divisão segura
    print(f"Divisão segura: 10 / 2 = {safe_divide(10, 2)}")
    print(f"Divisão segura: 10 / 0 = {safe_divide(10, 0)}")
    
    # Verificação de paridade
    print(f"4 é par? {is_even(4)}")
    print(f"7 é ímpar? {is_odd(7)}")
    
    # String aleatória
    print(f"String aleatória: {generate_random_string(8)}")
    
    # Fibonacci
    print(f"Sequência de Fibonacci (8 termos): {calculate_fibonacci(8)}")
    
    # Manipulação de strings
    print(f"Inverter 'Python': {reverse_string('Python')}")
    print(f"Vogais em 'Python': {count_vowels('Python')}")
    
    print()
    
    # 2. Validadores
    print("2. VALIDADORES")
    print("-" * 30)
    
    # Email
    emails = ["user@example.com", "invalid-email", "test@domain.co.uk"]
    for email in emails:
        print(f"Email '{email}': {'✓' if is_valid_email(email) else '✗'}")
    
    # CPF
    cpfs = ["11144477735", "123.456.789-09", "000.000.000-00"]
    for cpf in cpfs:
        print(f"CPF '{cpf}': {'✓' if is_valid_cpf(cpf) else '✗'}")
    
    # Telefone
    phones = ["(11) 99999-9999", "11999999999", "123"]
    for phone in phones:
        print(f"Telefone '{phone}': {'✓' if is_valid_phone(phone) else '✗'}")
    
    print()
    
    # 3. Formatadores
    print("3. FORMATADORES")
    print("-" * 30)
    
    # Moeda
    print(f"Moeda: {format_currency(1234.56)}")
    print(f"Moeda USD: {format_currency(1000, 'USD')}")
    
    # Telefone
    print(f"Telefone formatado: {format_phone('11999999999')}")
    
    # CPF
    print(f"CPF formatado: {format_cpf('12345678909')}")
    
    # CEP
    print(f"CEP formatado: {format_cep('01234567')}")
    
    # Porcentagem
    print(f"Porcentagem: {format_percentage(0.1234)}")
    
    # Tamanho de arquivo
    print(f"Tamanho de arquivo: {format_file_size(1048576)}")
    
    # Duração
    print(f"Duração: {format_duration(3661)}")
    
    print()
    
    # 4. Auxiliares de Dados
    print("4. AUXILIARES DE DADOS")
    print("-" * 30)
    
    # Achatar dicionário
    nested_dict = {'a': 1, 'b': {'c': 2, 'd': {'e': 3}}}
    flattened = flatten_dict(nested_dict)
    print(f"Dicionário aninhado: {nested_dict}")
    print(f"Dicionário achatado: {flattened}")
    
    # Agrupar dados
    users = [
        {'name': 'João', 'age': 25, 'city': 'São Paulo'},
        {'name': 'Maria', 'age': 30, 'city': 'Rio de Janeiro'},
        {'name': 'Pedro', 'age': 25, 'city': 'São Paulo'},
        {'name': 'Ana', 'age': 30, 'city': 'Belo Horizonte'}
    ]
    grouped_by_age = group_by_key(users, 'age')
    print(f"Usuários agrupados por idade: {len(grouped_by_age)} grupos")
    for age, group in grouped_by_age.items():
        print(f"  Idade {age}: {[user['name'] for user in group]}")
    
    # Remover duplicatas
    numbers = [1, 2, 2, 3, 1, 4, 2]
    unique_numbers = remove_duplicates(numbers)
    print(f"Números com duplicatas: {numbers}")
    print(f"Números únicos: {unique_numbers}")
    
    # Ordenar dicionário por valor
    scores = {'Alice': 85, 'Bob': 92, 'Charlie': 78, 'Diana': 95}
    sorted_scores = sort_dict_by_value(scores, reverse=True)
    print(f"Pontuações ordenadas: {sorted_scores}")
    
    # Acesso profundo
    data = {'user': {'profile': {'name': 'João', 'age': 30}}}
    name = deep_get(data, 'user.profile.name')
    print(f"Nome do usuário: {name}")
    
    print()
    print("=== Fim do Exemplo ===")

if __name__ == "__main__":
    main()
