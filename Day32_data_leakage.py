# *Data leakage is when information about the answer is available to the model during training, so test accuracy looks high but the model fails in real use.*

# 1. *Data leakage* — model ko answer ki information pehle se mil jana.
# 2. Pehchan: test accuracy bahut zyada high, jaise aaj 1.0, bina leakage 0.7 thi.
# 3. Answer wala column input me kabhi mat rakho.
# 4. Scaling/missing value bharna poore data par split se pehle karna bhi leakage hai. Pehle split, phir scaler sirf train par fit.

import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

np.random.seed(42)
hours = np.random.randint(1, 11, 100)
attendance = np.random.randint(40, 101, 100)
y = ((hours >= 5) & (attendance >= 60)).astype(int)
y[::10] = 1 - y[::10]

# Bina leakage: sirf hours aur attendance
X = np.column_stack([hours, attendance])

# Leakage ke saath: teesra column khud answer hai
X_leak = np.column_stack([hours, attendance, y])

for name, data in [("Bina leakage", X), ("Leakage ke saath", X_leak)]:
    X_train, X_test, y_train, y_test = train_test_split(
        data, y, test_size=0.2, random_state=42
    )
    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(X_train, y_train)
    print(name, "test accuracy:", accuracy_score(y_test, model.predict(X_test)))