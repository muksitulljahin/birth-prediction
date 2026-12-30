from loadData import DATA_PATH, load_data


def main() -> None:
    # Load the dataset
    data = load_data(DATA_PATH)
    print(f"Loaded {len(data)} rows and {len(data[0]) if data else 0} columns from {DATA_PATH.name}")
    print("\nFirst 5 rows:")
    for row in data[:5]:
        print(row)


if __name__ == "__main__":
    main()
