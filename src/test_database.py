from database_engine import execute_query

columns, results = execute_query(
    """
    SELECT department, COUNT(*) AS student_count
    FROM students
    GROUP BY department
    """
)

print("DEPARTMENT DISTRIBUTION:")

for row in results:
    print(row)