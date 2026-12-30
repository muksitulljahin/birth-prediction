from common.print_table import print_table
from loadData import DATA_PATH, load_data


def main() -> None:
    # Load the dataset
    data = load_data(DATA_PATH)
    print(f"Loaded {len(data)} rows and {len(data[0]) if data else 0} columns from {DATA_PATH.name}\n")
    print_table(data, max_rows=5, max_cols=5, max_col_width=20)


if __name__ == "__main__":
    main()
