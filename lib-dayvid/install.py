#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de instalação rápida para lib-dayvid
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Executa um comando e mostra o resultado"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} - Sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Erro:")
        print(f"   {e.stderr}")
        return False

def main():
    print("🚀 INSTALADOR DA BIBLIOTECA LIB-DAYVID")
    print("=" * 50)
    
    # Verificar se estamos no diretório correto
    if not os.path.exists("setup.py"):
        print("❌ Erro: Execute este script no diretório da biblioteca!")
        sys.exit(1)
    
    # Atualizar pip
    if not run_command("python -m pip install --upgrade pip", "Atualizando pip"):
        print("⚠️  Aviso: Não foi possível atualizar o pip, continuando...")
    
    # Instalar dependências
    if not run_command("pip install -r requirements.txt", "Instalando dependências"):
        print("❌ Erro: Não foi possível instalar as dependências!")
        sys.exit(1)
    
    # Instalar biblioteca em modo desenvolvimento
    if not run_command("pip install -e .", "Instalando biblioteca em modo desenvolvimento"):
        print("❌ Erro: Não foi possível instalar a biblioteca!")
        sys.exit(1)
    
    # Executar testes
    print("\n🧪 EXECUTANDO TESTES...")
    if run_command("python -m pytest tests/ -v", "Executando testes unitários"):
        print("\n🎉 INSTALAÇÃO CONCLUÍDA COM SUCESSO!")
        print("\n📋 Comandos úteis:")
        print("   python exemplo_uso.py     - Executar exemplo completo")
        print("   python teste_rapido.py    - Teste rápido")
        print("   python -m pytest tests/   - Executar todos os testes")
        print("   make help                 - Ver comandos disponíveis")
    else:
        print("\n⚠️  Instalação concluída, mas alguns testes falharam.")
        print("   Verifique os erros acima.")

if __name__ == "__main__":
    main()
