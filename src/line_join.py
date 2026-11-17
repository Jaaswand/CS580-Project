from src.semijoin import semijoin


def line_join(relations):
    reduced = [list(r) for r in relations]

    for i in range(len(reduced) - 2, -1, -1):
        reduced[i] = semijoin(reduced[i], reduced[i + 1])

    indexes = []

    for relation in reduced[1:]:
        index = {}

        for row in relation:
            if row[0] not in index:
                index[row[0]] = []

            index[row[0]].append(row[1])

        indexes.append(index)

    result = []

    def extend(current, level):
        if level == len(reduced):
            result.append(current)
            return

        key = current[-1]

        for value in indexes[level - 1].get(key, []):
            extend(current + (value,), level + 1)

    for row in reduced[0]:
        extend(row, 1)

    return result, reduced