import sys
sys.path.insert(0, '../src')

import pytest
from crawler import crawl
from unittest.mock import patch, Mock

root = 'https://quotes.toscrape.com'

def make_mock_response(html):
    mock = Mock()
    mock.text = html
    mock.raise_for_status = Mock()
    return mock

def test_crawl_returns_page_text():
    html = '<html><body>Hello world</body></html>'
    with patch('crawler.requests.get', return_value = make_mock_response(html)):
        with patch('crawler.time.sleep'):
            pages = crawl(root)
    assert root + '/' in pages
    assert 'Hello' in pages[root + '/']

def test_crawl_follows_internal_links():
    homepage_html = '<html><body><a href="/page/2/"></a><body><html>'

    page2_html = '<html><body>Page 2 Content</body></html>'

    responses = {
        root + '/': make_mock_response(homepage_html),
        root + '/page/2/': make_mock_response(page2_html)
    }

    with patch('crawler.requests.get', side_effect = lambda url: responses[url]):
        with patch('crawler.time.sleep'):
            pages = crawl(root)
    
    assert root + '/page/2/' in pages

def test_crawl_ignores_external_links():
    html = '<html><body><a href="https://external.com/page/">External</a></body></html>'

    with patch('crawler.requests.get', return_value = make_mock_response(html)):
        with patch('crawler.time.sleep'):
            pages = crawl(root)
    
    assert 'https://external.com/page/' not in pages

def test_crawl_does_not_revisit():
    html = '<html><body><a href="/">Home</a></body></html>'
    mock_get = Mock(return_value=make_mock_response(html))
    with patch('crawler.requests.get', mock_get):
        with patch('crawler.time.sleep'):
            pages = crawl(root)
    
    assert mock_get.call_count == 1

def test_request_failures():
    import requests as req
    html = '<html><body><a href="/broken/">Broken</a></body></html>'
    
    good_response = make_mock_response(html)
    bad_response = Mock()
    bad_response.raise_for_status.side_effect = req.RequestException('404')

    responses = {
        root + '/' : good_response,
        root + '/broken/' : bad_response
    }

    with patch('crawler.requests.get', side_effect = lambda url: responses[url]):
        with patch('crawler.time.sleep'):
            pages = crawl(root)
    
    assert root + '/broken/' not in pages
    assert root + '/' in pages