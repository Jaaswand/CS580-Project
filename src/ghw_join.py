def triangle_bag_binary(r1, r2, r3):
    r1 = set(r1)
    r2 = set(r2)
    r3 = set(r3)

    index = {}

    for a2, a3 in r2:
        index.setdefault(a2, []).append(a3)

    r12 = []

    for a1, a2 in r1:
        for a3 in index.get(a2, []):
            r12.append((a1, a2, a3))

    triangle = []

    for a1, a2, a3 in r12:
        if (a1, a3) in r3:
            triangle.append((a1, a2, a3))

    triangle = list(set(triangle))

    stats = {
        "r12_size": len(r12),
        "triangle_size": len(triangle)
    }

    return triangle, stats


def evaluate_with_bags(triangle, tail_relations):
    triangle = list(set(triangle))
    reduced_tail = [list(set(relation)) for relation in tail_relations]

    for i in range(len(reduced_tail) - 2, -1, -1):
        keys = {row[0] for row in reduced_tail[i + 1]}
        reduced_tail[i] = [
            row for row in reduced_tail[i]
            if row[1] in keys
        ]

    if reduced_tail:
        keys = {row[0] for row in reduced_tail[0]}
        triangle = [
            row for row in triangle
            if row[-1] in keys
        ]

    sizes_after_reduction = [len(triangle)]
    sizes_after_reduction.extend(len(relation) for relation in reduced_tail)

    indexes = []

    for relation in reduced_tail:
        index = {}

        for left_value, right_value in relation:
            index.setdefault(left_value, []).append(right_value)

        indexes.append(index)

    result = []

    def extend(row, level):
        if level == len(indexes):
            result.append(row)
            return

        for value in indexes[level].get(row[-1], []):
            extend(row + (value,), level + 1)

    for row in triangle:
        extend(row, 0)

    stats = {
        "sizes_after_reduction": sizes_after_reduction,
        "output_size": len(result)
    }

    return result, stats


def ghw_join(r1, r2, r3, tail_relations):
    triangle, triangle_stats = triangle_bag_binary(r1, r2, r3)
    result, bag_stats = evaluate_with_bags(triangle, tail_relations)

    stats = {
        "triangle_intermediate": triangle_stats["r12_size"],
        "triangle_size": triangle_stats["triangle_size"],
        "sizes_after_reduction": bag_stats["sizes_after_reduction"],
        "output_size": len(result)
    }

    return result, stats
