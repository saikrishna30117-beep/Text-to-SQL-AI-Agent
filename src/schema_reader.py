import sqlite3
from pathlib import Path

# Find project folder
current_file = Path(__file__)
project_folder = current_file.parent.parent

# Find database
database_path = project_folder / "database" / "company.db"


def get_schema():

    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    # Get all table names
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    tables = cursor.fetchall()

    schema = ""

    # Get columns from each table
    for table in tables:

        table_name = table[0]

        cursor.execute(f"PRAGMA table_info({table_name})")

        columns = cursor.fetchall()

        schema += f"\nTable: {table_name}\n"

        for column in columns:
            column_name = column[1]
            column_type = column[2]

            schema += f"- {column_name} ({column_type})\n"

    connection.close()

    return schema


# Test schema reader
if __name__ == "__main__":

    database_schema = get_schema()

    print("DATABASE SCHEMA:")
    print(database_schema)