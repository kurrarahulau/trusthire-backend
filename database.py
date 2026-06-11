import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
SCHEMA_FILE = BASE_DIR / "schema.sql"


def get_database_url() -> str:
    """Load and return DATABASE_URL from the local .env file."""
    load_dotenv(BASE_DIR / ".env")
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL is not set. Add it to your .env file.")

    return database_url


def get_connection():
    """Create a psycopg2 connection to Supabase PostgreSQL."""
    return psycopg2.connect(get_database_url())


def initialize_database() -> None:
    """Initialize the database schema from schema.sql."""
    with get_connection() as connection:
        with connection.cursor() as cursor:
            schema_sql = SCHEMA_FILE.read_text()
            cursor.execute(schema_sql)
        connection.commit()


if __name__ == "__main__":
    initialize_database()
    print("Database initialization completed successfully")
