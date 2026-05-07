import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

root = 'https://quotes.toscrape.com'

"""
We do not want to visit pages multiple times, ignore links we have seen before
i.e. links in the visited set
"""

def crawl(root):
    pages = {}
    to_visit = {root + '/'}
    visited = set()

    count = 1

    while to_visit:
        page = to_visit.pop()
        visited.add(page)

        try:
            res = requests.get(page)
            res.raise_for_status()
        except requests.RequestException:
            continue

        soup = BeautifulSoup(res.text, 'html.parser')

        pages[page] = soup.get_text()

        for link in soup.find_all('a'):
            href = link.get('href')
            if href:
                url = urljoin(root, href)
                if url not in visited and url not in to_visit and url.startswith(root):
                    to_visit.add(url)
        print(f'...Visiting page {count}...')
        count += 1
        time.sleep(6)

    print('Crawling complete')
    
    return pages