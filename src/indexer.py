import json
import re

def load_data():
    with open('pages.json', 'r', encoding='utf-8') as file:
        pages = json.load(file)
    return pages

def index(data):
    index = {}
    for url, text in data.items():
        text = text.lower()
        words = re.findall(r'[a-z]+', text)

        for position, word in enumerate(words):
            if word not in index:
                index[word] = {}
            if url not in index[word]:
                index[word][url] = {'frequency': 0, 'positions': []}
            index[word][url]['frequency'] += 1
            index[word][url]['positions'].append(position)
    
    return index