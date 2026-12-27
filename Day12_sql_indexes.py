# - Primary key = unique ID
# - Foreign key = connection column to another table
# - Index = shortcut for fast search
# - Normalisation = split tables, avoid repeat data

import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_employees_dept_id
    ON employees(dept_id)
""")

cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_employees_salary
    ON employees(salary)
""")

conn.commit()

print("Indexes created")

cursor.execute("""
    EXPLAIN QUERY PLAN
    SELECT name, salary
    FROM employees
    WHERE dept_id = 2
""")

for row in cursor.fetchall():
    print(row)


print("\nTable structure:")
cursor.execute("PRAGMA table_info(employees)")
for row in cursor.fetchall():
    print(row)

print("\nForeign keys:")
cursor.execute("PRAGMA foreign_key_list(employees)")
for row in cursor.fetchall():
    print(row)
conn.close()