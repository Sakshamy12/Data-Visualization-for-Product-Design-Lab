import pandas as pd
import numpy as np

df = pd.read_csv("dataset.csv")

print("\n\nQUESTION 4: DATA NORMALIZATION")

df['C_normalized'] = (
    (df['C'] - df['C'].min()) /
    (df['C'].max() - df['C'].min())
)

print("\nColumn C after Min-Max normalization:")
print(df[['C', 'C_normalized']])