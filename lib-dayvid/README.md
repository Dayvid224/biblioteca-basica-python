# lib-dayvid

Uma biblioteca Python versátil com utilitários úteis para desenvolvimento.

## 📦 Instalação

### Instalação Rápida (Recomendado)
```bash
# Clone o repositório
git clone https://github.com/SEU_USUARIO/lib-dayvid.git
cd lib-dayvid

# Execute o instalador automático
python install.py
```

### Instalação Manual
```bash
# Instalar dependências
pip install -r requirements.txt

# Instalar biblioteca em modo desenvolvimento
pip install -e .

# Executar testes
python -m pytest tests/ -v
```

### Instalação via pip (quando publicada)
```bash
pip install lib-dayvid
```

## 🚀 Funcionalidades

### Utilitários Gerais (`utils`)
- **Divisão segura**: `safe_divide()` - evita erros de divisão por zero
- **Verificação de paridade**: `is_even()`, `is_odd()`
- **Geração de strings aleatórias**: `generate_random_string()`
- **Sequência de Fibonacci**: `calculate_fibonacci()`
- **Manipulação de strings**: `reverse_string()`, `count_vowels()`
- **Divisão de listas**: `chunk_list()`

### Validadores (`validators`)
- **Email**: `is_valid_email()`
- **CPF**: `is_valid_cpf()`
- **CNPJ**: `is_valid_cnpj()`
- **Telefone**: `is_valid_phone()`
- **CEP**: `is_valid_cep()`
- **URL**: `is_valid_url()`
- **Data**: `is_valid_date()`

### Formatadores (`formatters`)
- **Moeda**: `format_currency()`
- **Telefone**: `format_phone()`
- **CPF**: `format_cpf()`
- **CNPJ**: `format_cnpj()`
- **CEP**: `format_cep()`
- **Porcentagem**: `format_percentage()`
- **Números**: `format_number()`
- **Tamanho de arquivo**: `format_file_size()`
- **Duração**: `format_duration()`

### Auxiliares de Dados (`data_helpers`)
- **Achatar dicionários**: `flatten_dict()`
- **Agrupar por chave**: `group_by_key()`
- **Remover duplicatas**: `remove_duplicates()`
- **Ordenar dicionários**: `sort_dict_by_value()`
- **Mesclar dicionários**: `merge_dicts()`
- **Filtrar dicionários**: `filter_dict()`
- **Acesso profundo**: `deep_get()`, `deep_set()`
- **Transpor matrizes**: `transpose_matrix()`

## 📖 Exemplos de Uso

### Utilitários Básicos

```python
from lib_dayvid import safe_divide, is_even, generate_random_string

# Divisão segura
result = safe_divide(10, 2)  # 5.0
result = safe_divide(10, 0)  # None

# Verificação de paridade
print(is_even(4))  # True
print(is_odd(7))   # True

# String aleatória
random_str = generate_random_string(10)  # "aB3xY9mK2p"
```

### Validação de Dados

```python
from lib_dayvid import is_valid_email, is_valid_cpf, is_valid_phone

# Validação de email
print(is_valid_email("user@example.com"))  # True

# Validação de CPF
print(is_valid_cpf("11144477735"))  # True

# Validação de telefone
print(is_valid_phone("(11) 99999-9999"))  # True
```

### Formatação de Dados

```python
from lib_dayvid import format_currency, format_phone, format_cpf

# Formatação de moeda
print(format_currency(1234.56))  # "R$ 1.234,56"

# Formatação de telefone
print(format_phone("11999999999"))  # "(11) 99999-9999"

# Formatação de CPF
print(format_cpf("12345678909"))  # "123.456.789-09"
```

### Manipulação de Dados

```python
from lib_dayvid import flatten_dict, group_by_key, remove_duplicates

# Achatar dicionário
data = {'a': 1, 'b': {'c': 2, 'd': 3}}
flattened = flatten_dict(data)  # {'a': 1, 'b.c': 2, 'b.d': 3}

# Agrupar dados
users = [
    {'name': 'João', 'age': 25},
    {'name': 'Maria', 'age': 30},
    {'name': 'Pedro', 'age': 25}
]
grouped = group_by_key(users, 'age')

# Remover duplicatas
numbers = [1, 2, 2, 3, 1]
unique = remove_duplicates(numbers)  # [1, 2, 3]
```

## 🧪 Testes

Execute os testes com pytest:

```bash
pytest tests/
```

## 📋 Requisitos

- Python 3.7+
- requests >= 2.25.0
- numpy >= 1.20.0
- pandas >= 1.3.0

## 🔧 Desenvolvimento

Para instalar em modo de desenvolvimento:

```bash
git clone https://github.com/dayvid/lib-dayvid.git
cd lib-dayvid
pip install -e .
```

Para instalar dependências de desenvolvimento:

```bash
pip install -e ".[dev]"
```

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor, abra uma issue ou pull request.

## 📞 Contato

- Autor: Dayvid
- Email: dayvid@example.com
- GitHub: [@dayvid](https://github.com/dayvid)

---

**lib-dayvid** - Simplificando o desenvolvimento Python! 🐍✨
