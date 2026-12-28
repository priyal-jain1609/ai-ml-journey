# 1. *Feature (X)* = input data. Aaj study hours.
# 2. *Label (y)* = answer jo predict karna hai. Aaj marks.
# 3. *Regression* = number predict karna. *Classification* = category predict karna.
# 4. *scikit-learn* ML library hai, venv me install ki, requirements me add ho gayi.
# 5. *LinearRegression* pehla model hai. Data me seedhi line jaisa pattern seekhta hai.
# 6. model.fit(X, y) = purane data se pattern seekhna.
# 7. model.predict([[9]]) = naye data par prediction. 9 hours → 97.75 marks, 2.5 hours → 46.29 marks.

# One line: *ML model purane data se pattern seekhta hai aur naye data par prediction deta hai.*

import numpy as np
from sklearn.linear_model import LinearRegression

# X = study hours (feature), y = marks (label)
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
y = np.array([35, 42, 50, 58, 66, 74, 82, 90])

model = LinearRegression()
model.fit(X, y)

print("9 hours par predicted marks:", model.predict([[9]]))
print("2.5 hours par predicted marks:", model.predict([[2.5]]))