import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Load environment variables from sample.env or .env if present
load_dotenv()


def get_db_connection():
    """
    Create a new MySQL connection using environment variables.
    Keep it simple (one connection per request) for beginner friendliness.
    """
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "password"),
            database=os.getenv("DB_NAME", "student_mgmt"),
            autocommit=True,
        )
        return connection
    except Error as err:
        # In a real app you might use logging; print is OK for a simple project.
        print(f"Database connection error: {err}")
        raise


def init_db_from_schema(schema_path: str = "schema.sql"):
    """
    Run the SQL file to set up tables.
    Useful for first-time setup or demos.
    """
    with open(schema_path, "r", encoding="utf-8") as file:
        schema_sql = file.read()

    with get_db_connection() as conn:
        cursor = conn.cursor()
        for statement in schema_sql.split(";"):
            stmt = statement.strip()
            if stmt:
                cursor.execute(stmt)
