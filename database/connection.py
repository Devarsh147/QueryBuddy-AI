import mysql.connector
from config import DB_CONFIG


def get_connection(db_config=None):
    config = db_config or DB_CONFIG

    return mysql.connector.connect(**config)

def test_connection(db_config):
    connection = get_connection(db_config)
    connection.close()
    return True

def get_database_schema():
    connection = get_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                TABLE_NAME,
                COLUMN_NAME,
                DATA_TYPE
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA = DATABASE()
            ORDER BY TABLE_NAME, ORDINAL_POSITION
        """)

        return cursor.fetchall()

    finally:
        connection.close()