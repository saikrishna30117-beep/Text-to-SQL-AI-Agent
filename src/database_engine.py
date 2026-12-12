
import sqlite3
from pathlib import Path


# Find the project directory
current_file = Path(__file__)
project_folder = current_file.parent.parent

# Locate the database
database_path = project_folder / "database" / "company.db"


# Create a reusable SQL execution function

def execute_query(sql_query):

    # Allow only SELECT queries
    if not sql_query.strip().upper().startswith("SELECT "):
        raise ValueError("Only SELECT queries are allowed!")

    # Open database in read-only mode
    connection = sqlite3.connect(
        database_path.as_uri() + "?mode=ro",
        uri=True
    )

    def authorizer(action, arg1, arg2, database_name, trigger_name):

        allowed_actions = {
            sqlite3.SQLITE_SELECT,
            sqlite3.SQLITE_READ,
            sqlite3.SQLITE_FUNCTION,
        }

        if action in allowed_actions:
            return sqlite3.SQLITE_OK

        return sqlite3.SQLITE_DENY

    connection.set_authorizer(authorizer)
    try:
        cursor = connection.cursor()

        # Execute SQL
        cursor.execute(sql_query)

        # Fetch results
        results = cursor.fetchall()

        # Get column names
        columns = [
            description[0]
            for description in cursor.description
        ]

        return columns, results

    finally:
        connection.close()


    # Connect to the database
    connection = sqlite3.connect(database_path)

    # Create a cursor
    cursor = connection.cursor()

    # Execute the SQL query
    cursor.execute(sql_query)

    # Get the results
    results = cursor.fetchall()

    # Get column names
    columns = [description[0] for description in cursor.description]

    # Close the connection
    connection.close()

    # Return both columns and results
    return columns, results



# Test different SQL queries
if __name__ == "__main__":

    # Query 1: Find all students
    query1 = "SELECT * FROM students"

    # Query 2: Find students from Chennai
    query2 = "SELECT * FROM students WHERE city = 'Chennai'"

    # Query 3: Find students scoring above 85
    query3 = "SELECT * FROM students WHERE marks > 85"

    # Query 4: Find employees earning above 50000
    query4 = "SELECT * FROM employees WHERE salary > 50000"

    # Query 5: Calculate average student marks
    query5 = "SELECT AVG(marks) FROM students"

    queries = [query1, query2, query3, query4, query5]

    for index, query in enumerate(queries, start=1):

        print(f"\nQUERY {index}:")
        print(query)

        columns, results = execute_query(query)

        print("COLUMNS:", columns)
        print("RESULTS:", results)

