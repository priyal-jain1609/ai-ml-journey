class Employees:
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
    
    def yearly_salary(self):
        return self.salary*12
    
    def is_high_earner(self):
        return self.salary>70000

emp1=Employees("Priyal",75000)
print(emp1.yearly_salary())
print(emp1.is_high_earner())

#-----------------------------------------------------------

import pandas as pd
df = pd.read_csv("employees.csv")
df["salary"]=df["salary"].fillna(df["salary"].median())

print(df.groupby("department")["salary"].mean())

#--------------------------------------------------------------

import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT e.name, d.dept_name,e.salary
    FROM employees e 
    INNER JOIN departments d ON e.dept_id=d.dept_id
    WHERE e.salary>80000 
    ORDER BY salary DESC
""")

for row in cursor.fetchall():
    print(row)

conn.close()