import sys
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.benchmark import load_relations, measure, write_json
from src.fhw_join import fhw_join
from src.generic_join import generic_join
from src.ghw_join import ghw_join


def main():
    dataset = "problem7_triangle_tail"
    relations = load_relations(dataset)
    bag_inputs = (*relations[:3], relations[3:])
    algorithms = [
        ("GenericJoin", generic_join, (relations,)),
        ("GHW", ghw_join, bag_inputs),
        ("FHW", fhw_join, bag_inputs),
    ]
    results = {}
    outputs = []
    for name, join, inputs in algorithms:
        (rows, stats), times = measure(join, *inputs)
        output = set(rows)
        if len(rows) != len(output):
            raise ValueError(f"{name} produced duplicate rows")
        outputs.append(output)
        runtime = median(times)
        results[name] = {**stats, "all_runs_ns": times, "median_runtime_ns": runtime}
        print(f"{name}: {len(rows)} rows, median {runtime / 1_000_000:.3f} ms")

    if not outputs[0] == outputs[1] == outputs[2]:
        raise ValueError("Problem 7 algorithms produced different tuples")
    write_json(7, {
        "dataset": dataset,
        "input_sizes": [len(relation) for relation in relations],
        "algorithms": results,
        "results_identical": True,
    })


if __name__ == "__main__":
    main()
