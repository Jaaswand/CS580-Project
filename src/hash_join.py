def hash_join(r1, r2):
    index = {}

    for b, c in r2:
        if b not in index:
            index[b] = []
        index[b].append(c)

    result = []

    for a, b in r1:
        for c in index.get(b, []):
            result.append((a, b, c))

    return result