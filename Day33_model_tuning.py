# *GridSearchCV tries all hyperparameter combinations and uses cross-validation to pick the best one.*

# 1. *Hyperparameter* — model banate time humari di hui setting, jaise max_depth, n_estimators.
# 2. *Model tuning* — best setting try karke dhoondhna.
# 3. *GridSearchCV* — saari settings try karke best batata hai. Aaj best max_depth=2 mila.
# 4. *Cross-validation (cv=5)* — train data 5 hisso me baant kar har setting 5 baar check, average score se faisla.
# 5. Tuning sirf train data par, test data last me ek baar.

import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split, GridSearchCV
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

param_grid = {"max_depth": [1, 2, 3, 4, 5, None]}
grid = GridSearchCV(DecisionTreeClassifier(random_state=42), param_grid, cv=5)
grid.fit(X_train, y_train)

print("Best max_depth:", grid.best_params_)
print("Best train score:", grid.best_score_)
print("Test accuracy:", accuracy_score(y_test, grid.predict(X_test)))