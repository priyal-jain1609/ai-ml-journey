# 1. *Pivot table* — department left side, city upar, beech me average salary. Do cheezon ko cross karke summary table.
# 2. *Datetime* — pd.to_datetime text date ko asli date banata hai. .dt.year / .dt.month se year-month nikaalte hain.
# 3. *Groupby year* — kis year me join karne walon ki average salary kitni hai.

# One line: *pivot summary table banata hai, datetime date se year/month nikaalta hai.*

import pandas as pd

df = pd.DataFrame({
    "department": ["Data", "Data", "Engineering", "Engineering", "HR", "HR"],
    "city": ["Pune", "Pune", "Pune", "Bengaluru", "Jaipur", "Pune"],
    "salary": [70000, 60000, 90000, 80000, 50000, 75000],
    "join_date": ["2025-01-10", "2025-03-15", "2024-11-01", "2025-06-20", "2024-08-05", "2025-09-01"]
})

pivot = df.pivot_table(index="department", columns="city", values="salary", aggfunc="mean", fill_value=0)
print(pivot)

df["join_date"] = pd.to_datetime(df["join_date"])
df["join_year"] = df["join_date"].dt.year
df["join_month"] = df["join_date"].dt.month

print(df)
print(df.groupby("join_year")["salary"].mean())