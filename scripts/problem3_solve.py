import sys
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.benchmark import RANDOM_DATASET, SELECTIVE_DATASET, load_relations, measure, write_json
from src.sequential_join import sequential_join


def main():
    results = []
    for dataset in (RANDOM_DATASET, SELECTIVE_DATASET):
        relations = load_relations(dataset)
        (rows, stats), times = measure(sequential_join, relations)
        runtime = median(times)
        results.append(
            {
                "dataset": dataset,
                "input_sizes": [len(relation) for relation in relations],
                "proper_intermediate_sizes": stats["intermediate_sizes"][1:-1],
                "output_tuples": len(rows),
                "all_runs_ns": times,
                "median_runtime_ns": runtime,
            }
        )
        print(f"{dataset}: {len(rows)} tuples, median {runtime / 1_000_000:.3f} ms")
    write_json(3, results)


if __name__ == "__main__":
    main()
