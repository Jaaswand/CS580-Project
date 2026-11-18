import sys
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.benchmark import RANDOM_DATASET, SELECTIVE_DATASET, load_relations, measure, write_json
from src.line_join import line_join


def main():
    results = []
    for dataset in (RANDOM_DATASET, SELECTIVE_DATASET):
        relations = load_relations(dataset)
        (rows, reduced), times = measure(line_join, relations)
        runtime = median(times)
        results.append(
            {
                "dataset": dataset,
                "input_sizes": [len(relation) for relation in relations],
                "reduced_sizes": [len(relation) for relation in reduced],
                "output_tuples": len(rows),
                "all_runs_ns": times,
                "median_runtime_ns": runtime,
            }
        )
        print(f"{dataset}: {len(rows)} tuples, median {runtime / 1_000_000:.3f} ms")
    write_json(2, results)


if __name__ == "__main__":
    main()
