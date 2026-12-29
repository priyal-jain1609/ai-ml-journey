# 1. *Scaling* — sab columns ko ek jaise chhote range me laana.
# 2. *StandardScaler* — values average ke aas-paas, negative matlab average se kam. Age 25 → -1.24.
# 3. *MinMaxScaler* — sab values 0 se 1 ke beech. Sabse chhoti 0, sabse badi 1.
# 4. fit_transform — pehle seekho, phir badlo.

import numpy as np
from sklearn.preprocessing import StandardScaler

from sklearn.preprocessing import StandardScaler, MinMaxScaler

X = np.array([
    [25, 70000],
    [30, 90000],
    [28, 60000],
    [35, 75000],
    [40, 95000]
])

print("Before scaling:")
print(X)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("After scaling:")
print(np.round(X_scaled, 2))

minmax = MinMaxScaler()
X_minmax = minmax.fit_transform(X)

print("MinMax scaling:")
print(np.round(X_minmax, 2))