import sys
sys.path.insert(0, '../src')

import pytest
from indexer import index

def test_frequency():
    pages = {'http://example.com': 'word and word'}
    result = index(pages)
    assert result['word']['http://example.com']['frequency'] == 2

def test_positions():
    pages = {'http://example.com': 'word and word'}
    result = index(pages)
    assert result['word']['http://example.com']['positions'] == [0, 2]

def test_not_case_sensitive():
    pages = {'http://example.com': 'word and Word and WORD'}
    result = index(pages)
    assert result['word']['http://example.com']['frequency'] == 3

def test_index_multiple_pages():
    pages = {
        'http://example.com/1': 'apple, banana',
        'http://example.com/2': 'banana, orange'
    }
    result = index(pages)
    assert 'http://example.com/1' in result['apple']
    assert 'http://example.com/1' in result['banana']
    assert 'http://example.com/2' in result['banana']
    assert 'http://example.com/2' in result['orange']

def test_index_word_not_present():
    pages = {'http://example.com' : 'word'}
    result = index(pages)
    assert 'banana' not in result

def test_index_strips_punctuation():
    pages = {'http://example.com': 'hello, world!'}
    result = index(pages)
    assert 'hello' in result
    assert 'world' in result