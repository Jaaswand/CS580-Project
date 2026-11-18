import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.benchmark import RANDOM_DATASET
from src.comparison import compare_joins


def main():
    compare_joins(RANDOM_DATASET, 4, "Problem 4 - Random 4-Line Join")


if __name__ == "__main__":
    main()
