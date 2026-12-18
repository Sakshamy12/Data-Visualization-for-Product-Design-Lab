import pandas as pd
import numpy as np

df = pd.read_csv("dataset.csv")

print("Original Dataset:")
print(df)

print("\n\nQUESTION 1: HANDLING MISSING DATA")

print("\nMissing values in each column:")
print(df.isnull().sum())

df_removed = df.dropna()
print("\nDataset after removing rows with missing values:")
print(df_removed)

df['A'] = df['A'].fillna(df['A'].mean())
df['B'] = df['B'].fillna("Unknown")
df['C'] = df['C'].fillna(df['C'].mean())
df['D'] = pd.to_datetime(df['D'])
df['D'] = df['D'].fillna(df['D'].median())

df.to_csv("dataset.csv", index=False)

print("\nDataset after filling missing values:")
print(df)
