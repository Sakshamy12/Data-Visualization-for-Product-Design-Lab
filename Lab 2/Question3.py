import pandas as pd
import numpy as np

df = pd.read_csv("dataset.csv")

print("\n\nQUESTION 3: OUTLIER DETECTION")

Q1 = df['A'].quantile(0.25)
Q3 = df['A'].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print("\nQ1 =", Q1)
print("Q3 =", Q3)
print("IQR =", IQR)
print("Lower Bound =", lower_bound)
print("Upper Bound =", upper_bound)

outliers = df[
    (df['A'] < lower_bound) |
    (df['A'] > upper_bound)
]

print("\nOutliers in column A:")
print(outliers)

df = df[
    (df['A'] >= lower_bound) &
    (df['A'] <= upper_bound)
]