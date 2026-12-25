
# Practical 26: Min-Max Scaling and Standardization

import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Original numerical data
data = {
    'Age': [20, 30, 40, 50],
    'Income': [20000, 40000, 60000, 80000]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Min-Max Scaling
minmax = MinMaxScaler()
minmax_data = minmax.fit_transform(df)

print("\nMin-Max Scaled Data:")
print(pd.DataFrame(minmax_data, columns=df.columns).round(2))

# Standardization
standard = StandardScaler()
standard_data = standard.fit_transform(df)

print("\nStandardized Data:")
print(pd.DataFrame(standard_data, columns=df.columns).round(2))

# Output:
# Original Data:
#    Age  Income
# 0   20   20000
# 1   30   40000
# 2   40   60000
# 3   50   80000
#
# Min-Max Scaled Data:
#     Age  Income
# 0  0.00    0.00
# 1  0.33    0.33
# 2  0.67    0.67
# 3  1.00    1.00
#
# Standardized Data:
#     Age  Income
# 0 -1.34   -1.34
# 1 -0.45   -0.45
# 2  0.45    0.45
# 3  1.34    1.34

