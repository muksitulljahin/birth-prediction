from Data_Preprocessing.loadData import  load_data


def main() -> None:
    # Load dataset as pandas DataFrame (just like Google Colab)
    df = load_data()
    
    print("\nRaw head:")
    print(df.head())

    # Drop nulls (ignoring mostly-empty columns so rows are preserved)
    df_clean = df.dropna()
    print(f"\nAfter drop_null: {df_clean.shape} (dropped {len(df) - len(df_clean)} rows)")
    print(df_clean.head())


if __name__ == "__main__":
    main()
