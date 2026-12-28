# 1. *Classification* = category predict karna. Aaj pass (1) ya fail (0).
# 2. *Regression* = number predict karna. Day 22 me marks 97.75.
# 3. *LogisticRegression* classification model hai. Andar probability (0 se 1) nikaalta hai, 0.5 se zyada ho to category 1, kam ho to 0. Isliye naam me regression hai.
# 4. *Accuracy* = kitne prediction sahi. Aaj 1.0, matlab sab sahi.
# 5. Group karna classification nahi hai, wo *clustering* hai.

# One line: *Regression number deta hai, classification category deta hai.*

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# X = study hours, y = 1 pass, 0 fail
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)
predicted = model.predict(X_test)

print("X_test hours:", X_test.ravel())
print("Actual:", y_test)
print("Predicted:", predicted)
print("Accuracy:", accuracy_score(y_test, predicted))
print("4.5 hours par prediction:", model.predict([[4.5]]))