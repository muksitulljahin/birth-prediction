from common.print_table import print_table
from Data_Preprocessing.encode import  encode_data
from Data_Preprocessing.loadData import DATA_PATH, load_data


def main() -> None:
    # Load the dataset
    data = load_data(DATA_PATH)
    print(f"Loaded {len(data)} rows and {len(data[0]) if data else 0} columns from {DATA_PATH.name}\n")
    print_table(data, start_rows=5, start_cols=15, max_col_width=20)
    
    encoded_data = encode_data(data)
    print_table(encoded_data, start_rows=5, start_cols=15, max_col_width=20)



if __name__ == "__main__":
    main()
