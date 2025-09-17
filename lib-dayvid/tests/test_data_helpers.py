"""
Testes para o módulo data_helpers da biblioteca lib-dayvid.
"""

import pytest
from lib_dayvid.data_helpers import (
    flatten_dict,
    group_by_key,
    remove_duplicates,
    sort_dict_by_value,
    merge_dicts,
    filter_dict,
    deep_get,
    deep_set,
    transpose_matrix,
    chunk_list
)


class TestFlattenDict:
    """Testes para a função flatten_dict."""
    
    def test_simple_dict(self):
        d = {'a': 1, 'b': 2}
        assert flatten_dict(d) == {'a': 1, 'b': 2}
    
    def test_nested_dict(self):
        d = {'a': 1, 'b': {'c': 2, 'd': 3}}
        assert flatten_dict(d) == {'a': 1, 'b.c': 2, 'b.d': 3}
    
    def test_deeply_nested_dict(self):
        d = {'a': {'b': {'c': 1}}}
        assert flatten_dict(d) == {'a.b.c': 1}
    
    def test_custom_separator(self):
        d = {'a': {'b': 1}}
        assert flatten_dict(d, sep='_') == {'a_b': 1}


class TestGroupByKey:
    """Testes para a função group_by_key."""
    
    def test_group_by_age(self):
        data = [
            {'name': 'João', 'age': 25},
            {'name': 'Maria', 'age': 30},
            {'name': 'Pedro', 'age': 25}
        ]
        result = group_by_key(data, 'age')
        expected = {
            25: [{'name': 'João', 'age': 25}, {'name': 'Pedro', 'age': 25}],
            30: [{'name': 'Maria', 'age': 30}]
        }
        assert result == expected
    
    def test_empty_list(self):
        assert group_by_key([], 'age') == {}


class TestRemoveDuplicates:
    """Testes para a função remove_duplicates."""
    
    def test_simple_list(self):
        lst = [1, 2, 2, 3, 1]
        assert remove_duplicates(lst) == [1, 2, 3]
    
    def test_with_key_function(self):
        data = [
            {'id': 1, 'name': 'A'},
            {'id': 2, 'name': 'B'},
            {'id': 1, 'name': 'C'}
        ]
        result = remove_duplicates(data, key=lambda x: x['id'])
        expected = [
            {'id': 1, 'name': 'A'},
            {'id': 2, 'name': 'B'}
        ]
        assert result == expected
    
    def test_empty_list(self):
        assert remove_duplicates([]) == []


class TestSortDictByValue:
    """Testes para a função sort_dict_by_value."""
    
    def test_ascending_sort(self):
        d = {'a': 3, 'b': 1, 'c': 2}
        result = sort_dict_by_value(d)
        expected = {'b': 1, 'c': 2, 'a': 3}
        assert result == expected
    
    def test_descending_sort(self):
        d = {'a': 3, 'b': 1, 'c': 2}
        result = sort_dict_by_value(d, reverse=True)
        expected = {'a': 3, 'c': 2, 'b': 1}
        assert result == expected


class TestMergeDicts:
    """Testes para a função merge_dicts."""
    
    def test_merge_two_dicts(self):
        d1 = {'a': 1, 'b': 2}
        d2 = {'b': 3, 'c': 4}
        result = merge_dicts(d1, d2)
        expected = {'a': 1, 'b': 3, 'c': 4}
        assert result == expected
    
    def test_merge_multiple_dicts(self):
        d1 = {'a': 1}
        d2 = {'b': 2}
        d3 = {'c': 3}
        result = merge_dicts(d1, d2, d3)
        expected = {'a': 1, 'b': 2, 'c': 3}
        assert result == expected


class TestFilterDict:
    """Testes para a função filter_dict."""
    
    def test_filter_by_value(self):
        d = {'a': 1, 'b': 2, 'c': 3}
        result = filter_dict(d, lambda k, v: v > 1)
        expected = {'b': 2, 'c': 3}
        assert result == expected
    
    def test_filter_by_key(self):
        d = {'apple': 1, 'banana': 2, 'cherry': 3}
        result = filter_dict(d, lambda k, v: k.startswith('a'))
        expected = {'apple': 1}
        assert result == expected


class TestDeepGet:
    """Testes para a função deep_get."""
    
    def test_string_keys(self):
        data = {'a': {'b': {'c': 42}}}
        assert deep_get(data, 'a.b.c') == 42
        assert deep_get(data, 'a.b.d') is None
    
    def test_list_keys(self):
        data = {'a': {'b': {'c': 42}}}
        assert deep_get(data, ['a', 'b', 'c']) == 42
        assert deep_get(data, ['a', 'b', 'd']) is None
    
    def test_default_value(self):
        data = {'a': {'b': {'c': 42}}}
        assert deep_get(data, 'a.b.d', default='not found') == 'not found'


class TestDeepSet:
    """Testes para a função deep_set."""
    
    def test_string_keys(self):
        data = {}
        deep_set(data, 'a.b.c', 42)
        expected = {'a': {'b': {'c': 42}}}
        assert data == expected
    
    def test_list_keys(self):
        data = {}
        deep_set(data, ['a', 'b', 'c'], 42)
        expected = {'a': {'b': {'c': 42}}}
        assert data == expected


class TestTransposeMatrix:
    """Testes para a função transpose_matrix."""
    
    def test_square_matrix(self):
        matrix = [[1, 2, 3], [4, 5, 6]]
        result = transpose_matrix(matrix)
        expected = [[1, 4], [2, 5], [3, 6]]
        assert result == expected
    
    def test_empty_matrix(self):
        assert transpose_matrix([]) == []


class TestChunkList:
    """Testes para a função chunk_list."""
    
    def test_even_chunks(self):
        lst = [1, 2, 3, 4, 5, 6]
        result = chunk_list(lst, 2)
        expected = [[1, 2], [3, 4], [5, 6]]
        assert result == expected
    
    def test_uneven_chunks(self):
        lst = [1, 2, 3, 4, 5]
        result = chunk_list(lst, 2)
        expected = [[1, 2], [3, 4], [5]]
        assert result == expected
    
    def test_empty_list(self):
        assert chunk_list([], 2) == []
