from src.hash_join import index_relation
from src.semijoin import semijoin


def line_join(relations):
    reduced = [list(relation) for relation in relations]
    for i in range(len(reduced) - 2, -1, -1):
        reduced[i] = semijoin(reduced[i], reduced[i + 1])

    indexes = [index_relation(relation) for relation in reduced[1:]]
    result = []

    def extend(prefix, depth):
        if depth == len(indexes):
            result.append(prefix)
            return
        for value in indexes[depth].get(prefix[-1], ()):
            extend(prefix + (value,), depth + 1)

    for row in reduced[0]:
        extend(row, 0)
    return result, reduced
