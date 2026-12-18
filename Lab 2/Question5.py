import pandas as pd
import numpy as np

df = pd.read_csv("dataset.csv")

print("\n\nQUESTION 5: DATA TRANSFORMATION")

df['E'] = np.log(df['A'])

df['F'] = pd.cut(
    df['C'],
    bins=3,
    labels=['Low', 'Medium', 'High']
)

print("\nFinal Dataset:")
print(df)