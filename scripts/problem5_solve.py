import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.benchmark import SELECTIVE_DATASET
from src.comparison import compare_joins


def main():
    compare_joins(SELECTIVE_DATASET, 5, "Problem 5 - Selective 4-Line Join")


if __name__ == "__main__":
    main()
