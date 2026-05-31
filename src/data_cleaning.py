import pandas as pd

# Load raw sales dataset
file_path = "data/raw_sales_data.csv"

try:
    # Try reading with different encoding
    df = pd.read_csv(file_path, encoding="latin1")

    print("Dataset loaded successfully!\n")

    # Display first 5 rows
    print("First 5 Rows:")
    print(df.head())

    # Dataset information
    print("\nDataset Info:")
    print(df.info())

    # Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Check duplicate rows
    duplicates = df.duplicated().sum()
    print(f"\nDuplicate Rows Found: {duplicates}")

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Remove missing values
    df.dropna(inplace=True)

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Save cleaned dataset
    cleaned_file = "data/cleaned_sales_data.csv"
    df.to_csv(cleaned_file, index=False)

    print("\nData cleaned successfully!")
    print(f"Cleaned data saved as: {cleaned_file}")

except FileNotFoundError:
    print("Error: raw_sales_data.csv file not found!")

except Exception as e:
    print(f"An error occurred: {e}")