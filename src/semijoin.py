def semijoin(left, right):
    keys = {row[0] for row in right}
    return [row for row in left if row[1] in keys]
