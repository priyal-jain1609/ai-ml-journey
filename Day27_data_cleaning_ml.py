# 1. df.isnull().sum() — har column me missing values ginta hai.
# 2. Number ki khali jagah *median* se bhari — age 29, salary 75000.
# 3. Text ki khali jagah *mode* se bhari — sabse zyada aaya naam, Pune.
# 4. pd.get_dummies text ko 0/1 columns me badalta hai — one-hot encoding. Jitni cities, utne se ek kam columns.
# 5. X = df.drop("leave", axis=1), y = df["leave"] — input aur answer alag kiye.
# One line: *Model ko saaf number data chahiye — missing bharo, text ko number banao.*

from sklearn.linear_model import LogisticRegression

import pandas as pd
import numpy as np

df = pd.DataFrame({
    "age": [25, 30, np.nan, 28, 35, np.nan, 40, 22],
    "city": ["Pune", "Delhi", "Pune", None, "Delhi", "Pune", "Delhi", "Pune"],
    "salary": [70000, 90000, 60000, 80000, None, 75000, 95000, 50000],
    "leave": [0, 1, 0, 0, 1, 0, 1, 0]
})

print(df)
print("Missing values:")
print(df.isnull().sum())

df["age"] = df["age"].fillna(df["age"].median())
df["salary"] = df["salary"].fillna(df["salary"].median())
df["city"] = df["city"].fillna(df["city"].mode()[0])

print("After cleaning:")
print(df)
print(df.isnull().sum())

df = pd.get_dummies(df, columns=["city"], drop_first=True, dtype=int)

print("After encoding:")
print(df)

X = df.drop("leave", axis=1)
y = df["leave"]

model = LogisticRegression(max_iter=1000)
model.fit(X, y)

print("X columns:", list(X.columns))
print("Predicted:", model.predict(X))
print("Actual:", list(y))