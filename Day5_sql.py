import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS employees")
cursor.execute("DROP TABLE IF EXISTS departments")

cursor.execute("""
CREATE TABLE departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT,
    location TEXT
)
""")

cursor.execute("""
CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT,
    dept_id INTEGER,
    city TEXT,
    salary INTEGER
)
""")

departments = [
    (1, "Data", "Pune"),
    (2, "Engineering", "Pune"),
    (3, "HR", "Jaipur"),
    (4, "Sales", "Mumbai"),
]

employees = [
    (1, "Asha", 1, "Pune", 70000),
    (2, "Rahul", 1, "Bengaluru", 60000),
    (3, "Meera", 2, "Pune", 90000),
    (4, "Karan", 2, "Hyderabad", 80000),
    (5, "Priya", 3, "Ajmer", 50000),
    (6, "Arjun", 3, "Jaipur", 75000),
    (7, "Sana", 1, "Pune", 75000),
    (8, "Vikram", 2, "Pune", 95000),
    (9, "Neha", None, "Delhi", 65000),
]

cursor.executemany("INSERT INTO departments VALUES (?, ?, ?)", departments)
cursor.executemany("INSERT INTO employees VALUES (?, ?, ?, ?, ?)", employees)
conn.commit()

print("Database ready")

#---------------------------------------------

print("\nEmployees with salary > 70000:")
for row in cursor.execute("""
    SELECT name, salary
    FROM employees
    WHERE salary > 70000
    ORDER BY salary DESC
"""):
    print(row)

print("\nAverage salary by department id:")
for row in cursor.execute("""
    SELECT dept_id, AVG(salary), COUNT(*)
    FROM employees
    GROUP BY dept_id
"""):
    print(row)


print("\nEmployee with department name (INNER JOIN):")
for row in cursor.execute("""
    SELECT e.name, d.dept_name, e.salary
    FROM employees e
    JOIN departments d ON e.dept_id = d.dept_id
"""):
    print(row)

print("\nAll employees, even without department (LEFT JOIN):")
for row in cursor.execute("""
    SELECT e.name, d.dept_name
    FROM employees e
    LEFT JOIN departments d ON e.dept_id = d.dept_id
"""):
    print(row)

print("\nEmployees per department, including empty departments:")
for row in cursor.execute("""
    SELECT d.dept_name, COUNT(e.emp_id)
    FROM departments d
    LEFT JOIN employees e ON e.dept_id = d.dept_id
    GROUP BY d.dept_name
"""):
    print(row)


#Here if we write Count(*) then it will give Sales as 1 because it take NULL as emp id
print("\nEmployees per department, including empty departments:")
for row in cursor.execute("""
    SELECT d.dept_name, COUNT(*)
    FROM departments d
    LEFT JOIN employees e ON e.dept_id = d.dept_id
    GROUP BY d.dept_name
"""):
    print(row)

#--------------------------------------

print("\nEmployees name and salary of emp in pune, highest salary first")
for row in cursor.execute("""
    SELECT name, salary
    FROM employees
    WHERE city="Pune"
    ORDER  BY salary DESC
"""):
    print(row)

print("\nDept name and avg where avg sal is above 75000")
for row in cursor.execute("""
    SELECT d.dept_name, avg(e.salary)
    FROM departments d
    LEFT JOIN employees e ON e.dept_id = d.dept_id
    GROUP BY d.dept_name
    HAVING avg(e.salary)>75000
"""):  
    print(row)

print("\n name and sal of the highest paid")
for row in cursor.execute("""
    SELECT name, salary
    FROM employees
    WHERE salary=(
                    SELECT MAX(salary)
                    FROM employees
                    )
"""):
    print(row)