"""
Módulo de auxiliares para manipulação de dados da biblioteca lib-dayvid.

Este módulo contém funções úteis para manipulação e transformação de dados,
incluindo operações com dicionários, listas e estruturas de dados comuns.
"""

from typing import Any, Dict, List, Union, Callable, Optional


def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '.') -> Dict[str, Any]:
    """
    Achata um dicionário aninhado em um dicionário de um nível.
    
    Args:
        d: Dicionário a ser achatado
        parent_key: Chave pai para recursão
        sep: Separador para as chaves (padrão: '.')
        
    Returns:
        Dicionário achatado
        
    Examples:
        >>> flatten_dict({'a': 1, 'b': {'c': 2, 'd': 3}})
        {'a': 1, 'b.c': 2, 'b.d': 3}
    """
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def group_by_key(items: List[Dict[str, Any]], key: str) -> Dict[Any, List[Dict[str, Any]]]:
    """
    Agrupa uma lista de dicionários por uma chave específica.
    
    Args:
        items: Lista de dicionários
        key: Chave para agrupamento
        
    Returns:
        Dicionário com os itens agrupados pela chave
        
    Examples:
        >>> data = [{'name': 'João', 'age': 25}, {'name': 'Maria', 'age': 30}, {'name': 'Pedro', 'age': 25}]
        >>> group_by_key(data, 'age')
        {25: [{'name': 'João', 'age': 25}, {'name': 'Pedro', 'age': 25}], 30: [{'name': 'Maria', 'age': 30}]}
    """
    grouped = {}
    for item in items:
        group_value = item.get(key)
        if group_value not in grouped:
            grouped[group_value] = []
        grouped[group_value].append(item)
    return grouped


def remove_duplicates(lst: List[Any], key: Optional[Callable] = None) -> List[Any]:
    """
    Remove duplicatas de uma lista mantendo a ordem.
    
    Args:
        lst: Lista a ser processada
        key: Função para extrair chave de comparação (opcional)
        
    Returns:
        Lista sem duplicatas
        
    Examples:
        >>> remove_duplicates([1, 2, 2, 3, 1])
        [1, 2, 3]
        >>> remove_duplicates([{'id': 1, 'name': 'A'}, {'id': 2, 'name': 'B'}, {'id': 1, 'name': 'C'}], key=lambda x: x['id'])
        [{'id': 1, 'name': 'A'}, {'id': 2, 'name': 'B'}]
    """
    if key is None:
        seen = set()
        result = []
        for item in lst:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result
    else:
        seen = set()
        result = []
        for item in lst:
            key_value = key(item)
            if key_value not in seen:
                seen.add(key_value)
                result.append(item)
        return result


def sort_dict_by_value(d: Dict[str, Any], reverse: bool = False) -> Dict[str, Any]:
    """
    Ordena um dicionário por seus valores.
    
    Args:
        d: Dicionário a ser ordenado
        reverse: Se deve ordenar em ordem decrescente
        
    Returns:
        Dicionário ordenado por valores
        
    Examples:
        >>> sort_dict_by_value({'a': 3, 'b': 1, 'c': 2})
        {'b': 1, 'c': 2, 'a': 3}
        >>> sort_dict_by_value({'a': 3, 'b': 1, 'c': 2}, reverse=True)
        {'a': 3, 'c': 2, 'b': 1}
    """
    return dict(sorted(d.items(), key=lambda x: x[1], reverse=reverse))


def merge_dicts(*dicts: Dict[str, Any]) -> Dict[str, Any]:
    """
    Mescla múltiplos dicionários em um só.
    
    Args:
        *dicts: Dicionários a serem mesclados
        
    Returns:
        Dicionário mesclado (últimos valores sobrescrevem os primeiros)
        
    Examples:
        >>> merge_dicts({'a': 1, 'b': 2}, {'b': 3, 'c': 4})
        {'a': 1, 'b': 3, 'c': 4}
    """
    result = {}
    for d in dicts:
        result.update(d)
    return result


def filter_dict(d: Dict[str, Any], predicate: Callable[[str, Any], bool]) -> Dict[str, Any]:
    """
    Filtra um dicionário baseado em uma função predicado.
    
    Args:
        d: Dicionário a ser filtrado
        predicate: Função que recebe (chave, valor) e retorna bool
        
    Returns:
        Dicionário filtrado
        
    Examples:
        >>> filter_dict({'a': 1, 'b': 2, 'c': 3}, lambda k, v: v > 1)
        {'b': 2, 'c': 3}
    """
    return {k: v for k, v in d.items() if predicate(k, v)}


def deep_get(d: Dict[str, Any], keys: Union[str, List[str]], default: Any = None) -> Any:
    """
    Obtém um valor de um dicionário aninhado usando uma chave ou lista de chaves.
    
    Args:
        d: Dicionário
        keys: Chave ou lista de chaves para navegação
        default: Valor padrão se a chave não for encontrada
        
    Returns:
        Valor encontrado ou valor padrão
        
    Examples:
        >>> data = {'a': {'b': {'c': 42}}}
        >>> deep_get(data, ['a', 'b', 'c'])
        42
        >>> deep_get(data, 'a.b.c')
        42
    """
    if isinstance(keys, str):
        keys = keys.split('.')
    
    current = d
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current


def deep_set(d: Dict[str, Any], keys: Union[str, List[str]], value: Any) -> None:
    """
    Define um valor em um dicionário aninhado usando uma chave ou lista de chaves.
    
    Args:
        d: Dicionário
        keys: Chave ou lista de chaves para navegação
        value: Valor a ser definido
        
    Examples:
        >>> data = {}
        >>> deep_set(data, ['a', 'b', 'c'], 42)
        >>> data
        {'a': {'b': {'c': 42}}}
    """
    if isinstance(keys, str):
        keys = keys.split('.')
    
    current = d
    for key in keys[:-1]:
        if key not in current or not isinstance(current[key], dict):
            current[key] = {}
        current = current[key]
    current[keys[-1]] = value


def transpose_matrix(matrix: List[List[Any]]) -> List[List[Any]]:
    """
    Transpõe uma matriz (lista de listas).
    
    Args:
        matrix: Matriz a ser transposta
        
    Returns:
        Matriz transposta
        
    Examples:
        >>> transpose_matrix([[1, 2, 3], [4, 5, 6]])
        [[1, 4], [2, 5], [3, 6]]
    """
    if not matrix:
        return []
    return list(map(list, zip(*matrix)))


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
