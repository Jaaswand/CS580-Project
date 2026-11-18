import subprocess
import sys
from collections import Counter
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.benchmark import ROOT, RUNS, SELECTIVE_DATASET, load_relations, write_json
from src.line_join import line_join
from src.sequential_join import sequential_join


def main():
    sql_dir = ROOT / "mysql"
    query = (sql_dir / "query.sql").read_text().strip()
    statements = [
        (sql_dir / "create_tables.sql").read_text(),
        (sql_dir / "load_data.sql").read_text(),
        "SELECT VERSION();",
        "SELECT (SELECT COUNT(*) FROM R1), (SELECT COUNT(*) FROM R2), "
        "(SELECT COUNT(*) FROM R3), (SELECT COUNT(*) FROM R4);"
    ]
    for _ in range(RUNS):
        statements.extend([
            "SET @started = NOW(6);",
            query,
            "SELECT 'elapsed_us', TIMESTAMPDIFF(MICROSECOND, @started, NOW(6));"
        ])
    statements.append("EXPLAIN ANALYZE " + query)
    run = subprocess.run(
        ["mysql", *sys.argv[1:], "--local-infile=1", "--batch", "--raw", "--skip-column-names"],
        cwd=ROOT, input="\n".join(statements), text=True, stdout=subprocess.PIPE, check=True
    )

    lines = iter(run.stdout.splitlines())
    version = next(lines)
    input_sizes = list(map(int, next(lines).split()))
    relations = load_relations(SELECTIVE_DATASET)
    if input_sizes != [len(relation) for relation in relations]:
        raise ValueError("MySQL input counts differ from the source files")

    line_rows, _ = line_join(relations)
    sequential_rows, _ = sequential_join(relations)
    expected = Counter(line_rows)
    if Counter(sequential_rows) != expected:
        raise ValueError("The two Python joins disagree")

    times = []
    for _ in range(RUNS):
        rows = Counter()
        for line in lines:
            fields = line.split("\t")
            if fields[0] == "elapsed_us":
                times.append(int(fields[1]))
                break
            rows[tuple(map(int, fields))] += 1
        else:
            raise ValueError("MySQL timing record missing")
        if rows != expected:
            raise ValueError("MySQL output differs from the Python joins")

    plan = "\n".join(lines).strip()
    runtime = median(times) / 1000
    results = {
        "mysql_version": version,
        "input_sizes": input_sizes,
        "output_tuples": len(line_rows),
        "matches_both_python_joins": True,
        "all_runs_us": times,
        "median_runtime_ms": runtime,
        "explain_analyze": plan,
    }
    write_json(6, results)
    print(f"MySQL {version}: {len(line_rows)} tuples, median {runtime:.3f} ms")
    print("All five outputs match both Python joins.")
    print(plan)


if __name__ == "__main__":
    main()
