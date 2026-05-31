import mysql.connector

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="hemand",
        database="sales_analysis"
    )

    if connection.is_connected():
        print("Connected to MySQL successfully!")

except Exception as e:
    print("Error:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
        print("Connection closed.")