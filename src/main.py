import json
from crawler import crawl
from indexer import index
from search import index_print, index_find

root = 'https://quotes.toscrape.com'
index_file = '../data/index.json'

loaded = None

while True:
    user_input = input('> ').strip()

    if user_input == 'build':
        pages = crawl(root)
        loaded = index(pages)
        with open(index_file, 'w') as f:
            json.dump(loaded, f)
        print('Inverted index built and saved')
    
    elif user_input == 'load':
        try:
            with open(index_file, 'r') as f:
                loaded = json.load(f)
            print('Index loaded')
        except FileNotFoundError:
            print('No saved index found, run build first')
    
    elif user_input.startswith('print '):
        if loaded is None:
            print('No index loaded')
        else:
            word = user_input[6:]
            index_print(loaded, word)
    
    elif user_input.startswith('find '):
        if loaded is None:
            print('No index loaded')
        else:
            words = user_input[5:].split()
            index_find(loaded, words)
    elif user_input == 'exit':
        break
    else:
        print('Invalid command')