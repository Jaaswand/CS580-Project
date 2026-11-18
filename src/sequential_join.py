from src.hash_join import hash_join


def sequential_join(relations):
    result = list(relations[0])
    intermediate_sizes = [len(result)]

    for relation in relations[1:]:
        result = hash_join(result, relation)
        intermediate_sizes.append(len(result))

    stats = {
        "intermediate_sizes": intermediate_sizes,
        "max_intermediate": max(intermediate_sizes),
        "output_size": len(result),
    }

    return result, stats
