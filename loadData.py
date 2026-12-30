import csv
from pathlib import Path

DATA_PATH = Path(__file__).parent / "birth-weight-dataset-2026.csv"


def load_data(file_path: str | Path = DATA_PATH) -> list[dict[str, str]]:
    """Load rows from the CSV dataset as a list of dictionaries."""
    with open(file_path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))