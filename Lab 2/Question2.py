import pandas as pd
import numpy as np

df = pd.read_csv("dataset.csv")

print("\nQUESTION 2: DATA TYPE CONVERSION")

df['A'] = df['A'].astype(int)
df['B'] = df['B'].astype('category')
df['D'] = pd.to_datetime(df['D'])

print("\nData types after conversion:")
print(df.dtypes)
