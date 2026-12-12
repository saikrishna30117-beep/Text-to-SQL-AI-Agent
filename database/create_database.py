
import sqlite3
from pathlib import Path

# 1. Find the project folder
current_file = Path(__file__)
project_folder = current_file.parent.parent

# 2. Find the database
database_path = project_folder / "database" / "company.db"

print("DATABASE PATH:", database_path)

# 3. Connect to database
connection = sqlite3.connect(database_path)
cursor = connection.cursor()

# 4. Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    marks INTEGER,
    city TEXT
)
""")

# 5. Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    role TEXT,
    salary INTEGER,
    city TEXT
)
""")

# 6. Add missing students
new_students = [
    ("Arun", "CSE", 92, "Chennai"),
    ("Priya", "IT", 85, "Bangalore"),
    ("Rahul", "CSE", 78, "Chennai"),
    ("Divya", "ECE", 95, "Coimbatore"),
    ("Karthik", "IT", 88, "Chennai"),
    ("Sneha", "CSE", 91, "Chennai"),
    ("Ajay", "IT", 82, "Hyderabad"),
    ("Kavya", "ECE", 89, "Bangalore"),
    ("Manoj", "CSE", 76, "Coimbatore"),
    ("Nisha", "IT", 94, "Chennai")
]

for student in new_students:

    cursor.execute("""
    SELECT COUNT(*) FROM students WHERE name = ?
    """, (student[0],))

    exists = cursor.fetchone()[0]

    if exists == 0:
        cursor.execute("""
        INSERT INTO students (name, department, marks, city)
        VALUES (?, ?, ?, ?)
        """, student)

# 7. Add employees only if table is empty
cursor.execute("SELECT COUNT(*) FROM employees")
employee_count = cursor.fetchone()[0]

if employee_count == 0:

    employees = [
        ("Ravi", "Developer", 60000, "Chennai"),
        ("Anita", "Data Analyst", 50000, "Bangalore"),
        ("Vijay", "AI Engineer", 85000, "Chennai"),
        ("Meena", "Designer", 45000, "Coimbatore"),
        ("Suresh", "Manager", 90000, "Chennai")
    ]

    cursor.executemany("""
    INSERT INTO employees (name, role, salary, city)
    VALUES (?, ?, ?, ?)
    """, employees)

# 8. Save changes
connection.commit()

# 9. Verify records
cursor.execute("SELECT COUNT(*) FROM students")
student_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM employees")
employee_count = cursor.fetchone()[0]

print("TOTAL STUDENTS:", student_count)
print("TOTAL EMPLOYEES:", employee_count)

# 10. Close connection
connection.close()

print("Database initialized successfully!")

