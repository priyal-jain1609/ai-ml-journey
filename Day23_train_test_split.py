# - Train data se model seekhta hai, test data se check hota hai.
# - test_size=0.2 = 20% test. random_state=42 = har run same split.
# - Predicted actual ke paas aaya, matlab model unseen data par kaam kar raha hai.

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([35, 42, 50, 58, 66, 74, 82, 90, 95, 98])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Train rows:", len(X_train))
print("Test rows:", len(X_test))
print("X_test:", X_test.ravel())
print("y_test:", y_test)

model = LinearRegression()
model.fit(X_train, y_train)

print("Predicted:", model.predict(X_test))
print("Actual:", y_test)