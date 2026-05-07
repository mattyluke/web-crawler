from indexer import index, load_data

def index_print(index, word):
    print(index[word])

def index_find(index, words):
    url_sets = []
    for word in words:
        url_sets.append(set(index[word].keys()))

    results = url_sets[0].intersection(*url_sets[1:])
    
    return results

data = load_data()
inverted_index = index(data)

print(index_find(inverted_index, ['love', 'war']))