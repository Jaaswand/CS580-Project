import sys
import json
from pathlib import Path
from time import perf_counter
from statistics import median

root = Path(__file__).resolve().parents[1]
sys.path.append(str(root))

from src.hash_join import hash_join


def load_relation(path):
    rows = []

    with open(path) as file:
        for line in file:
            x, y = map(int, line.split())
            rows.append((x, y))

    return rows


def main():
    data_dir = root / "data" / "problem1_hash_join"
    results_dir = root / "results"

    results_dir.mkdir(exist_ok=True)

    r1 = load_relation(data_dir / "R1.txt")
    r2 = load_relation(data_dir / "R2.txt")

    times = []
    result = []

    for _ in range(5):
        start = perf_counter()
        result = hash_join(r1, r2)
        end = perf_counter()
        times.append(end - start)

    runtime = median(times)

    print("Problem 1 - Hash Join")
    print(f"R1 tuples: {len(r1)}")
    print(f"R2 tuples: {len(r2)}")
    print(f"Output tuples: {len(result)}")
    print(f"Median runtime: {runtime * 1000:.3f} ms")
    print()
    print("First 5 output tuples:")

    for row in result[:5]:
        print(row)

    run_data = {
        "problem": 1,
        "algorithm": "hash_join",
        "r1_tuples": len(r1),
        "r2_tuples": len(r2),
        "output_tuples": len(result),
        "median_runtime_ms": round(runtime * 1000, 3),
        "all_runs_ms": [round(t * 1000, 3) for t in times],
        "first_5_output_tuples": result[:5]
    }

    with open(results_dir / "problem1_results.json", "w") as file:
        json.dump(run_data, file, indent=4)

    print()
    print("Results saved to results/problem1_results.json")


if __name__ == "__main__":
    main()