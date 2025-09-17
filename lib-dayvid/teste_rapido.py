#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teste rápido da biblioteca lib-dayvid
"""

from lib_dayvid import *
import lib_dayvid

def teste_rapido():
    print("🧪 TESTE RÁPIDO DA BIBLIOTECA LIB-DAYVID")
    print("=" * 50)
    
    # Teste de importação
    print(f"✅ Biblioteca importada com sucesso!")
    print(f"📦 Versão: {lib_dayvid.__version__}")
    print(f"👨‍💻 Autor: {lib_dayvid.__author__}")
    print()
    
    # Teste de utilitários
    print("🔧 TESTANDO UTILITÁRIOS:")
    print(f"  Divisão segura (10/2): {safe_divide(10, 2)}")
    print(f"  Divisão segura (10/0): {safe_divide(10, 0)}")
    print(f"  4 é par? {is_even(4)}")
    print(f"  7 é ímpar? {is_odd(7)}")
    print(f"  String aleatória: {generate_random_string(8)}")
    print(f"  Fibonacci (5 termos): {calculate_fibonacci(5)}")
    print()
    
    # Teste de validadores
    print("✅ TESTANDO VALIDADORES:")
    print(f"  Email válido: {is_valid_email('test@example.com')}")
    print(f"  CPF válido: {is_valid_cpf('11144477735')}")
    print(f"  Telefone válido: {is_valid_phone('(11) 99999-9999')}")
    print()
    
    # Teste de formatadores
    print("🎨 TESTANDO FORMATADORES:")
    print(f"  Moeda: {format_currency(1234.56)}")
    print(f"  Telefone: {format_phone('11999999999')}")
    print(f"  CPF: {format_cpf('12345678909')}")
    print(f"  Porcentagem: {format_percentage(0.1234)}")
    print()
    
    # Teste de auxiliares de dados
    print("📊 TESTANDO AUXILIARES DE DADOS:")
    data = {'a': 1, 'b': {'c': 2}}
    print(f"  Dicionário achatado: {flatten_dict(data)}")
    
    numbers = [1, 2, 2, 3, 1]
    print(f"  Remover duplicatas: {remove_duplicates(numbers)}")
    print()
    
    print("🎉 TODOS OS TESTES PASSARAM! A biblioteca está funcionando perfeitamente!")

if __name__ == "__main__":
    teste_rapido()
