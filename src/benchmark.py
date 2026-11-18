import json
from pathlib import Path
from time import perf_counter_ns


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "CS580_4line_student_datasets" / "data"
RESULTS_DIR = ROOT / "results"
RANDOM_DATASET = "problem4_random_4line"
SELECTIVE_DATASET = "problem5_selective_4line"
RUNS = 5


def load_relation(path):
    rows = []
    with path.open(encoding="utf-8") as source:
        for line in source:
            left, right = map(int, line.split())
            rows.append((left, right))
    return rows


def load_relations(dataset):
    directory = DATA_DIR / dataset
    schema = json.loads((directory / "schema.json").read_text(encoding="utf-8"))
    return [load_relation(directory / relation["file"]) for relation in schema["relations"]]


def measure(join, *inputs):
    durations = []
    for _ in range(RUNS):
        result = None
        start = perf_counter_ns()
        result = join(*inputs)
        durations.append(perf_counter_ns() - start)
    return result, durations


def write_result(filename, content):
    RESULTS_DIR.mkdir(exist_ok=True)
    (RESULTS_DIR / filename).write_text(content, encoding="utf-8")


def write_json(problem, data):
    write_result(f"problem{problem}_results.json", json.dumps(data, indent=4) + "\n")
