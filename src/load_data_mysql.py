import pandas as pd
import mysql.connector

try:
    # Connect to MySQL
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="hemand",
        database="sales_analysis"
    )

    cursor = connection.cursor()

    print("Connected to MySQL successfully!")

    # Load CSV
    df = pd.read_csv(
        "data/cleaned_sales_data.csv",
        encoding="latin1"
    )

    print("Original rows:", len(df))
    print("Columns:", df.columns.tolist())

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    # Remove row_id column
    if 'row_id' in df.columns:
        df.drop(columns=['row_id'], inplace=True)

    # Convert dates
    df['order_date'] = pd.to_datetime(
        df['order_date'],
        format='%m/%d/%Y',
        errors='coerce'
    )

    df['ship_date'] = pd.to_datetime(
        df['ship_date'],
        format='%m/%d/%Y',
        errors='coerce'
    )

    # Remove invalid rows
    df.dropna(inplace=True)

    print("Rows after cleaning:", len(df))

    # Convert date to MySQL format
    df['order_date'] = df['order_date'].dt.strftime('%Y-%m-%d')
    df['ship_date'] = df['ship_date'].dt.strftime('%Y-%m-%d')

    # SQL query
    insert_query = """
    INSERT INTO sales_data (
        order_id,
        order_date,
        ship_date,
        ship_mode,
        customer_id,
        customer_name,
        segment,
        country,
        city,
        state,
        postal_code,
        region,
        product_id,
        category,
        sub_category,
        product_name,
        sales,
        quantity,
        discount,
        profit
    )
    VALUES (
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s
    )
    """

    inserted_count = 0

    for _, row in df.iterrows():
        try:
            cursor.execute(insert_query, tuple(row))
            inserted_count += 1
        except Exception as row_error:
            print("Error in row:")
            print(row)
            print(row_error)
            break

    connection.commit()

    print(f"{inserted_count} rows inserted successfully!")

except Exception as e:
    print("Error:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection closed.")