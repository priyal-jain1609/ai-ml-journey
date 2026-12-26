# 1. NumPy array from list, shape, mean/max/min
# 2. Maths on all values together without loop: salaries + 5000
# 3. Boolean filtering: salaries[salaries > 70000]
# 4. 2D array (3,3) — rows people, columns age/salary/experience, data[:, 1] picks salary column
# 5. pandas merge = SQL JOIN in pandas, apply + lambda creates new column using rule

# One line: *NumPy for fast number maths and ML input, pandas merge/apply for joining tables and creating new columns.*

import numpy as np 

import pandas as pd

salaries = np.array([70000,60000,90000,80000,50000]) #convert python list into NumPy array

print(salaries)
print("Shape:",salaries.shape)
print("Mean:",salaries.mean())
print("Max:",salaries.max())
print("Min:",salaries.min())
print("Salaries + 5000 bonus:", salaries+5000) #added to every value without loop
print("High Earners:", salaries[salaries>70000])


data = np.array([
    [25, 70000, 3],
    [30, 90000, 5],
    [28, 60000, 2],
])

print(data)
print("2D Shape:", data.shape)
print("First row:", data[0])
print("Salary column:", data[:, 1])
print("Average salary:", data[:, 1].mean())

#--------------------------------

employees = pd.DataFrame({
    "name": ["Asha", "Rahul", "Meera"],
    "dept_id": [1, 1, 2],
    "salary": [70000, 60000, 90000],
})

departments = pd.DataFrame({
    "dept_id": [1, 2],
    "dept_name": ["Data", "Engineering"],
})

merged = pd.merge(employees, departments, on="dept_id", how="left")
print(merged)

merged["salary_level"] = merged["salary"].apply(     #.apply is used to run this rule to every salary
    lambda salary: "High" if salary > 70000 else "Normal"
)
print(merged)