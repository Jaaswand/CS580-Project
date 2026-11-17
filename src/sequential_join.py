def sequential_join(relations):
    result = list(relations[0])
    intermediate_sizes = [len(result)]

    for relation in relations[1:]:
        index = {}

        for left_value, right_value in relation:
            if left_value not in index:
                index[left_value] = []

            index[left_value].append(right_value)

        joined = []

        for row in result:
            key = row[-1]

            for value in index.get(key, []):
                joined.append(row + (value,))

        result = joined
        intermediate_sizes.append(len(result))

    stats = {
        "intermediate_sizes": intermediate_sizes,
        "max_intermediate": max(intermediate_sizes),
        "output_size": len(result)
    }

    return result, stats