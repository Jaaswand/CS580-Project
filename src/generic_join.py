def build_index(relation):
    index = {}

    for left, right in set(relation):
        index.setdefault(left, set()).add(right)

    return index


def triangle_generic(r1, r2, r3):
    i1 = build_index(r1)
    i2 = build_index(r2)
    i3 = build_index(r3)

    result = []

    for a1 in set(i1) & set(i3):
        for a2 in i1[a1] & set(i2):
            a3_values = i2.get(a2, set()) & i3.get(a1, set())

            for a3 in a3_values:
                result.append((a1, a2, a3))

    return result


def generic_join(relations):
    r1, r2, r3, r4, r5, r6, r7, r8, r9, r10 = relations

    i1 = build_index(r1)
    i2 = build_index(r2)
    i3 = build_index(r3)
    i4 = build_index(r4)
    i5 = build_index(r5)
    i6 = build_index(r6)
    i7 = build_index(r7)
    i8 = build_index(r8)
    i9 = build_index(r9)
    i10 = build_index(r10)

    result = []
    triangle_count = 0

    for a1 in set(i1) & set(i3):
        for a2 in i1[a1] & set(i2):
            a3_values = (
                i2.get(a2, set())
                & i3.get(a1, set())
                & set(i4)
            )

            for a3 in a3_values:
                triangle_count += 1

                for a4 in i4.get(a3, set()) & set(i5):
                    for a5 in i5.get(a4, set()) & set(i6):
                        for a6 in i6.get(a5, set()) & set(i7):
                            for a7 in i7.get(a6, set()) & set(i8):
                                for a8 in i8.get(a7, set()) & set(i9):
                                    for a9 in i9.get(a8, set()) & set(i10):
                                        for a10 in i10.get(a9, set()):
                                            result.append(
                                                (
                                                    a1,
                                                    a2,
                                                    a3,
                                                    a4,
                                                    a5,
                                                    a6,
                                                    a7,
                                                    a8,
                                                    a9,
                                                    a10
                                                )
                                            )

    stats = {
        "triangle_size": triangle_count,
        "output_size": len(result)
    }

    return result, stats