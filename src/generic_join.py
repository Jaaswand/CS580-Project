def build_index(relation):
    index = {}
    for left, right in relation:
        index.setdefault(left, set()).add(right)
    return index


def iter_triangles(r1, r2, r3):
    by_a1 = build_index(r1)
    by_a2 = build_index(r2)
    closing_edges = build_index(r3)
    a2_keys = set(by_a2)

    for a1 in by_a1.keys() & closing_edges.keys():
        for a2 in by_a1[a1] & a2_keys:
            for a3 in by_a2[a2] & closing_edges[a1]:
                yield a1, a2, a3


def triangle_generic(r1, r2, r3):
    return list(iter_triangles(r1, r2, r3))


def generic_join(relations):
    tail = [build_index(relation) for relation in relations[3:]]
    domains = [set(index) for index in tail]
    result = []
    triangle_count = 0

    def extend(prefix, depth):
        values = tail[depth][prefix[-1]]
        if depth + 1 == len(tail):
            result.extend(prefix + (value,) for value in values)
            return
        for value in values & domains[depth + 1]:
            extend(prefix + (value,), depth + 1)

    for triangle in iter_triangles(*relations[:3]):
        triangle_count += 1
        if triangle[-1] in domains[0]:
            extend(triangle, 0)

    return result, {"triangle_size": triangle_count, "output_size": len(result)}
