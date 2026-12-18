import pandas as pd

df = pd.read_csv("testset.csv")

df = df[["datetime_utc", " _tempm"]]

filtered_df  = df[(df[" _tempm"] < 10) | (df[" _tempm"] > 40)]

print(filtered_df)

filtered_df.to_csv("Extreme_days.csv", index=False)
