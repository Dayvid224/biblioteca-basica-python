# Makefile para lib-dayvid
.PHONY: help install test test-cov clean build publish

help:  ## Mostra esta ajuda
	@echo "Comandos disponíveis:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install:  ## Instala a biblioteca em modo de desenvolvimento
	pip install -e .

install-dev:  ## Instala dependências de desenvolvimento
	pip install -e ".[dev]"

test:  ## Executa todos os testes
	python -m pytest tests/ -v

test-cov:  ## Executa testes com cobertura
	python -m pytest tests/ --cov=lib_dayvid --cov-report=html --cov-report=term

test-fast:  ## Executa testes rapidamente
	python -m pytest tests/ -x

clean:  ## Limpa arquivos temporários
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf .pytest_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build:  ## Constrói o pacote
	python -m build

check:  ## Verifica o código com linting
	flake8 lib_dayvid/ tests/
	mypy lib_dayvid/

format:  ## Formata o código
	black lib_dayvid/ tests/

example:  ## Executa o exemplo de uso
	python exemplo_uso.py

quick-test:  ## Teste rápido
	python teste_rapido.py

all: clean install-dev test-cov  ## Executa limpeza, instalação e testes completos
