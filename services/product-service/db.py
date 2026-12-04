import mysql.connector
import os


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "retail-mysql"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME", "retail_db"),
        user=os.getenv("DB_USER", "root"),
        password=os.environ["DB_PASSWORD"]
    )


def check_db_connection():
    connection = None

    try:
        connection = get_db_connection()

        if connection.is_connected():
            return True

    except mysql.connector.Error as error:
        print(f"Database connection failed: {error}")
        return False

    finally:
        if connection and connection.is_connected():
            connection.close()

    return False