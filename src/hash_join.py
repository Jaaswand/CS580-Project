from collections import defaultdict


def index_relation(relation):
    index = defaultdict(list)
    for key, value in relation:
        index[key].append(value)
    return index


def hash_join(r1, r2):
    index = index_relation(r2)
    result = []
    for row in r1:
        prefix = tuple(row)
        for value in index.get(prefix[-1], ()):
            result.append(prefix + (value,))
    return result
