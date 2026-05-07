def index_print(index, word):
    try:
        stats = index[word]
    except KeyError:
        print(f'No index for {word}')
        return
    print(stats)

def index_find(index, words):
    url_sets = []
    for word in words:
        try:
            url_sets.append(set(index[word].keys()))
        except KeyError:
            print("No index contains all words")
            return

    results = url_sets[0].intersection(*url_sets[1:])
    print(results)