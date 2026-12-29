# 1. *Decision Tree* — sawal pooch-pooch kar data baantta hai, end me class deta hai.
# 2. Sawal tree khud data se seekhta hai — hours <= 4.50 humne nahi likha tha.
# 3. max_depth=3 — tree ki gehrai rokta hai, taaki data rat na le.
# 4. export_text — tree ke sawal padhne ke liye.


import numpy as np
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# X = [study hours, attendance percent], y = 1 pass, 0 fail
X = np.array([
    [1, 40], [2, 50], [3, 55], [2, 70], [4, 60],
    [5, 65], [6, 70], [7, 80], [8, 85], [9, 90],
    [3, 45], [6, 55], [5, 75], [8, 60], [4, 80]
])
y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

predicted = model.predict(X_test)
print("Actual:", y_test)
print("Predicted:", predicted)
print("Accuracy:", accuracy_score(y_test, predicted))
print(export_text(model, feature_names=["hours", "attendance"]))