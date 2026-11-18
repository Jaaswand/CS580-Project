import sys
from pathlib import Path
from time import perf_counter
from statistics import median

root = Path(__file__).resolve().parents[1]
sys.path.append(str(root))

from src.generic_join import generic_join
from src.ghw_join import ghw_join
from src.fhw_join import fhw_join


def load_relation(path):
    rows = []

    with open(path) as file:
        for line in file:
            x, y = map(int, line.split())
            rows.append((x, y))

    return rows


def main():
    data_dir = (
        root
        / "CS580_4line_student_datasets"
        / "data"
        / "problem7_triangle_tail"
    )

    relations = []

    for i in range(1, 11):
        relations.append(
            load_relation(data_dir / f"R{i}.txt")
        )

    tail = relations[3:]

    generic_times = []
    ghw_times = []
    fhw_times = []

    generic_result = []
    generic_stats = {}

    for _ in range(5):
        start = perf_counter()
        generic_result, generic_stats = generic_join(relations)
        generic_times.append(perf_counter() - start)

    ghw_result = []
    ghw_stats = {}

    for _ in range(5):
        start = perf_counter()
        ghw_result, ghw_stats = ghw_join(
            relations[0],
            relations[1],
            relations[2],
            tail
        )
        ghw_times.append(perf_counter() - start)

    fhw_result = []
    fhw_stats = {}

    for _ in range(5):
        start = perf_counter()
        fhw_result, fhw_stats = fhw_join(
            relations[0],
            relations[1],
            relations[2],
            tail
        )
        fhw_times.append(perf_counter() - start)

    generic_runtime = median(generic_times)
    ghw_runtime = median(ghw_times)
    fhw_runtime = median(fhw_times)

    generic_set = set(generic_result)
    ghw_set = set(ghw_result)
    fhw_set = set(fhw_result)

    identical = generic_set == ghw_set == fhw_set

    output = [
        "Problem 7 - Triangle + Tail Query",
        ""
    ]

    for i, relation in enumerate(relations, start=1):
        output.append(f"R{i} tuples: {len(relation)}")

    output.extend([
        "",
        "GenericJoin",
        f"Output tuples: {len(generic_set)}",
        f"Median runtime: {generic_runtime * 1000:.3f} ms",
        f"Triangle size: {generic_stats['triangle_size']}",
        "",
        "GHW",
        f"Output tuples: {len(ghw_set)}",
        f"Median runtime: {ghw_runtime * 1000:.3f} ms",
        f"R1 join R2 intermediate: {ghw_stats['triangle_intermediate']}",
        f"Triangle size: {ghw_stats['triangle_size']}",
        f"Sizes after reduction: {ghw_stats['sizes_after_reduction']}",
        "",
        "FHW",
        f"Output tuples: {len(fhw_set)}",
        f"Median runtime: {fhw_runtime * 1000:.3f} ms",
        f"Triangle size: {fhw_stats['triangle_size']}",
        f"Sizes after reduction: {fhw_stats['sizes_after_reduction']}",
        "",
        f"All results identical: {identical}"
    ])

    for line in output:
        print(line)

    results_dir = root / "results"
    results_dir.mkdir(exist_ok=True)

    results_file = results_dir / "problem7_results.txt"

    with open(results_file, "w") as file:
        for line in output:
            file.write(line + "\n")

    print()
    print(f"Results saved to: {results_file}")


if __name__ == "__main__":
    main()