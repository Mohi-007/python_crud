import mysql.connector

try:
    # Connect without specifying database
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password=''
    )
    cursor = connection.cursor()
    # Create database if it doesn't exist
    cursor.execute("CREATE DATABASE IF NOT EXISTS attendance_db")
    print("Database attendance_db created successfully or already exists.")
    cursor.close()
    connection.close()
except mysql.connector.Error as err:
    print(f"Error: {err}")
