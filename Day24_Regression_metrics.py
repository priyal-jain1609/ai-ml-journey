# - MAE = average galti, chhota better.
# - RMSE = galti, badi galti ko zyada penalty, chhota better.
# - R2 = pattern kitna samjha, 1 ke paas better.

# Simple words me:

# *Regression* matlab number predict karna — jaise marks, price, salary.

# *Metric* matlab model ko check karne ka number. Model sahi hai ya galat, ye batata hai.

# *Regression metric* matlab number prediction kitni sahi hai, ye check karna.

# Kyu chahiye? Kyunki sirf prediction dekh kar nahi pata chalta model achha hai ya bura. Actual 95 tha, predicted 94.68 aaya — galti sirf 0.32. Ye galti number me chahiye, taaki:
# 1. Do models compare kar sakein — kiski galti kam hai.
# 2. Interview me bol sakein model kitna sahi tha.

# Aaj ke 3 metrics wahi kaam karte hain — MAE average galti, RMSE badi galti ko zyada penalty, R2 pattern kitna samjha.


import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([35, 42, 50, 58, 66, 74, 82, 90, 95, 98])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)
predicted = model.predict(X_test)

print("Actual:", y_test)
print("Predicted:", predicted)
print("MAE:", mean_absolute_error(y_test, predicted))
print("RMSE:", np.sqrt(mean_squared_error(y_test, predicted)))
print("R2:", r2_score(y_test, predicted))