from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "birth-weight-dataset-2026.csv"


def load_data(file_path: str | Path = DATA_PATH) -> pd.DataFrame:
    """Load the CSV dataset as a pandas DataFrame."""
    return pd.read_csv(file_path)
