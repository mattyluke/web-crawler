import sys
sys.path.insert(0, '../src')

import pytest
from search import index_print, index_find

def test_print_word(capsys):
    index = {
        'word': {
            'http://example.com': {'frequency': 2, 'positions': [0, 5]}
        }
    }
    index_print(index, 'word')
    captured = capsys.readouterr()
    assert 'http://example.com' in captured.out
    assert '2' in captured.out
    assert '[0, 5]' in captured.out

def test_print_word_non(capsys):
    index = {
        'word': {
            'http://example.com': {'frequency': 2, 'positions': [0, 5]}
        }
    }
    index_print(index, 'banana')
    captured = capsys.readouterr()
    assert captured.out == 'No index for banana\n'

def test_find_single_word(capsys):
    index = {
        'word': {
            'http://example.com': {'frequency': 2, 'positions': [0, 5]}
        }
    }
    index_find(index, ['word'])
    captured = capsys.readouterr()
    assert 'http://example.com' in captured.out

def test_find_multiple_words(capsys):
    index = {
        'apple': {
            'http://example.com/1': {'frequency': 1, 'positions': [0]},
            'http://example.com/2': {'frequency': 1, 'positions': [0]},
        },
        'banana': {
            'http://example.com/2': {'frequency': 1, 'positions': [0]},
            'http://example.com/3': {'frequency': 1, 'positions': [0]},
        }
    }
    index_find(index, ['apple', 'banana'])
    captured = capsys.readouterr()
    assert 'http://example.com/2' in captured.out
    assert 'http://example.com/1' not in captured.out
    assert 'http://example.com/3' not in captured.out

def test_find_non(capsys):
    index = {
        'apple': {
            'http://example.com': {'frequency': 1, 'positions': [0]}
        }
    }
    index_find(index, ['banana'])
    captured = capsys.readouterr()
    assert captured.out == 'No index contains all words\n'