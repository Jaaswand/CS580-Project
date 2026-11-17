import sys
from pathlib import Path
from time import perf_counter
from statistics import median
from collections import Counter

root = Path(__file__).resolve().parents[1]
sys.path.append(str(root))

from src.line_join import line_join
from src.sequential_join import sequential_join


def load_relation(path):
    rows = []

    with open(path) as file:
        for line in file:
            x, y = map(int, line.split())
            rows.append((x, y))

    return rows


def main():
    data_dir = root / "data" / "problem5_selective_4line"

    relations = []

    for i in range(1, 5):
        relations.append(load_relation(data_dir / f"R{i}.txt"))

    line_times = []
    sequential_times = []

    line_result = []
    reduced = []

    for _ in range(5):
        start = perf_counter()
        line_result, reduced = line_join(relations)
        line_times.append(perf_counter() - start)

    sequential_result = []
    sequential_stats = {}

    for _ in range(5):
        start = perf_counter()
        sequential_result, sequential_stats = sequential_join(relations)
        sequential_times.append(perf_counter() - start)

    line_runtime = median(line_times)
    sequential_runtime = median(sequential_times)

    identical = Counter(line_result) == Counter(sequential_result)

    reduced_sizes = [len(r) for r in reduced]

    output = [
        "Problem 5 - Selective 4-Line Join",
        "",
        f"R1 tuples: {len(relations[0])}",
        f"R2 tuples: {len(relations[1])}",
        f"R3 tuples: {len(relations[2])}",
        f"R4 tuples: {len(relations[3])}",
        "",
        "Problem 2 - Simplified Yannakakis",
        f"Output tuples: {len(line_result)}",
        f"Median runtime: {line_runtime * 1000:.3f} ms",
        f"Sizes after reduction: {reduced_sizes}",
        "",
        "Problem 3 - Sequential Join",
        f"Output tuples: {len(sequential_result)}",
        f"Median runtime: {sequential_runtime * 1000:.3f} ms",
        f"Intermediate sizes: {sequential_stats['intermediate_sizes']}",
        f"Maximum intermediate size: {sequential_stats['max_intermediate']}",
        "",
        f"Results identical: {identical}"
    ]

    for line in output:
        print(line)

    results_dir = root / "results"
    results_dir.mkdir(exist_ok=True)

    results_file = results_dir / "problem5_results.txt"

    with open(results_file, "w") as file:
        for line in output:
            file.write(line + "\n")

    print()
    print(f"Results saved to: {results_file}")


if __name__ == "__main__":
    main()