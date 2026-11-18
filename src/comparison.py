from collections import Counter
from statistics import median

from src.benchmark import load_relations, measure, write_json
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

    results = {
        "dataset": dataset,
        "input_sizes": [len(relation) for relation in relations],
        "line_join": {
            "output_tuples": len(line_result),
            "all_runs_ns": line_times,
            "median_runtime_ns": line_runtime,
            "reduced_sizes": reduced_sizes,
        },
        "sequential_join": {
            "output_tuples": len(sequential_result),
            "all_runs_ns": sequential_times,
            "median_runtime_ns": sequential_runtime,
            "proper_intermediate_sizes": intermediate_sizes,
            "max_intermediate_size": max(intermediate_sizes),
        },
        "results_identical": identical,
    }
    write_json(problem, results)
    print(title)
    print(f"Line join: {len(line_result)} tuples, median {line_runtime / 1_000_000:.3f} ms")
    print(f"Sequential join: {len(sequential_result)} tuples, median {sequential_runtime / 1_000_000:.3f} ms")
    print(f"Results identical: {identical}")
