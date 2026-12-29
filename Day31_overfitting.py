# *Overfitting is when the model memorizes training data, so train accuracy is high but test accuracy drops on new data.*

# 1. *Overfitting* — model train data rat leta hai, naye data par kamzor pad jata hai.
# 2. Pehchan: train accuracy high, test accuracy low. Aaj train 1.00, test 0.65.
# 3. Tree zyada gehra (max_depth=None) to ratna zyada. Gehrai rokna (max_depth=3) overfitting kam karta hai.
# 4. Isliye model hamesha test data par check karte hain, train par nahi.

import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

np.random.seed(42)
hours = np.random.randint(1, 11, 100)
attendance = np.random.randint(40, 101, 100)
X = np.column_stack([hours, attendance])
y = ((hours >= 5) & (attendance >= 60)).astype(int)
y[::10] = 1 - y[::10]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

for depth in [1, 2, 3, 5, None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)
    train_acc = accuracy_score(y_train, model.predict(X_train))
    test_acc = accuracy_score(y_test, model.predict(X_test))
    print(f"max_depth={depth}: train {train_acc:.2f}, test {test_acc:.2f}")