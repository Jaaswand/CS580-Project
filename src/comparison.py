from collections import Counter
from statistics import median

from src.benchmark import load_relations, measure, write_result
from src.line_join import line_join
from src.sequential_join import sequential_join


def compare_joins(dataset, problem, title):
    relations = load_relations(dataset)
    (line_result, reduced), line_times = measure(line_join, relations)
    (sequential_result, stats), sequential_times = measure(sequential_join, relations)
    line_runtime = median(line_times)
    sequential_runtime = median(sequential_times)
    reduced_sizes = [len(relation) for relation in reduced]
    intermediate_sizes = stats["intermediate_sizes"][1:-1]
    identical = Counter(line_result) == Counter(sequential_result)

    output = [
        title,
        "",
        f"R1 tuples: {len(relations[0])}",
        f"R2 tuples: {len(relations[1])}",
        f"R3 tuples: {len(relations[2])}",
        f"R4 tuples: {len(relations[3])}",
        "",
        "Problem 2 - Simplified Yannakakis",
        f"Output tuples: {len(line_result)}",
        f"Median runtime: {line_runtime / 1_000_000:.3f} ms",
        f"Run times (ns): {line_times}",
        f"Sizes after reduction: {reduced_sizes}",
        "",
        "Problem 3 - Sequential Join",
        f"Output tuples: {len(sequential_result)}",
        f"Median runtime: {sequential_runtime / 1_000_000:.3f} ms",
        f"Run times (ns): {sequential_times}",
        f"Intermediate sizes (after R2 and R3): {intermediate_sizes}",
        f"Maximum intermediate size: {max(intermediate_sizes)}",
        "",
        f"Results identical: {identical}",
    ]

    report = "\n".join(output)
    write_result(f"problem{problem}_results.txt", report + "\n")
    print(report)
