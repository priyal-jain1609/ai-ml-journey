# *Median is used for missing values because outliers pull the mean, but the median stays stable.*

# 1. *Mean* — average. Outlier use kheench deta hai. Aaj mean 190000, asli salary 50000-95000.
# 2. *Median* — beech wali value. Outlier ka asar nahi. Aaj 77500.
# 3. *Outlier* — baaki values se bahut alag value, jaise salary 1000000.
# 4. *Standard deviation* — values average se kitni door-door hain. Bada matlab zyada faili hui.
# 5. *Correlation* — do columns saath badhte hain ya nahi. 1 ke paas strong, 0 ke paas koi sambandh nahi, -1 ke paas ulta sambandh.

import numpy as np
import pandas as pd

salary = np.array([50000, 60000, 70000, 75000, 80000, 90000, 95000, 1000000])
print("Mean:", salary.mean())
print("Median:", np.median(salary))
print("Std:", salary.std())

df = pd.DataFrame({
    "hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "marks": [35, 42, 50, 55, 62, 70, 76, 84, 90, 97],
    "shoe_size": [7, 9, 6, 8, 7, 10, 6, 9, 8, 7]
})
print(df.corr())