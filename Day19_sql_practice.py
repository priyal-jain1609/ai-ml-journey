import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT city, COUNT(*), AVG(salary)
    from employees
    GROUP BY city
    ORDER BY AVG(salary) DESC


""")
print("Q1")
for row in cursor.fetchall():
    print(row)


cursor.execute("""
    SELECT e.name, e.salary, d.dept_name
    FROM employees e 
    INNER JOIN departments d 
    ON e.dept_id=d.dept_id
    WHERE e.salary= (SELECT MAX(salary) FROM employees WHERE dept_id=e.dept_id)

""")
print("Q2")
for row in cursor.fetchall():
    print(row)


cursor.execute("""
    SELECT d.dept_name, COUNT(e.emp_id), COALESCE(SUM(e.salary),0)
    FROM departments d
    LEFT JOIN employees e 
    ON d.dept_id=e.dept_id
    GROUP BY d.dept_name
    ORDER BY SUM(e.salary) DESC

""")
print("Q3")
for row in cursor.fetchall():
    print(row)
conn.close()