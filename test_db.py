import os
import mysql.connector

try:
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="querybuddy_user",
        password=os.environ.get("DATABASE_PASSWORD"),
        database="QUERY_BUDDY_BD"
    )

    print("Database connection successful!")

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM STUDENTS")
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    print("Database connection failed:")
    print(error)