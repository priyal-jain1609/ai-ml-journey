# 1. *Random Forest* — bahut saare decision trees, sab vote karte hain, majority answer final.
# 2. Har tree thoda alag data dekhta hai, isliye ek tree ki galti sab par nahi padti.
# 3. n_estimators=100 — 100 trees.
# 4. feature_importances_ — kaunsa column kitna important. Aaj hours 0.57, attendance 0.43.


import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X = np.array([
    [1, 40], [2, 50], [3, 55], [2, 70], [4, 60],
    [5, 65], [6, 70], [7, 80], [8, 85], [9, 90],
    [3, 45], [6, 55], [5, 75], [8, 60], [4, 80]
])
y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

predicted = model.predict(X_test)
print("Actual:", y_test)
print("Predicted:", predicted)
print("Accuracy:", accuracy_score(y_test, predicted))
print("Feature importance:", model.feature_importances_)