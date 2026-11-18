import sys
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.benchmark import RESULTS_DIR, load_relations, measure, write_json
from src.hash_join import hash_join


def main():
    r1, r2 = load_relations("problem1_hash_join")
    result, times = measure(hash_join, r1, r2)
    runtime = median(times)
    run_data = {
        "problem": 1,
        "algorithm": "hash_join",
        "r1_tuples": len(r1),
        "r2_tuples": len(r2),
        "output_tuples": len(result),
        "median_runtime_ms": round(runtime / 1_000_000, 3),
        "all_runs_ns": times,
        "all_runs_ms": [round(t / 1_000_000, 3) for t in times],
        "first_5_output_tuples": result[:5],
    }

    write_json(1, run_data)
    with (RESULTS_DIR / "problem1_join.txt").open("w", encoding="utf-8") as output:
        for a, b, c in result:
            output.write(f"{a} {b} {c}\n")
    print(f"Hash join: {len(result)} tuples, median {runtime / 1_000_000:.3f} ms")


if __name__ == "__main__":
    main()
