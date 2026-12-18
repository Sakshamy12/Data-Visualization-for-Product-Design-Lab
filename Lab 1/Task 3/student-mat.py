import pandas as pd

df = pd.read_csv("student-mat.csv") 

df = df[["sex", "age", "Dalc", "Walc"]] 

filtered_df = df[(df["Dalc"] > 4) | (df["Walc"] > 4)]
print(filtered_df) 

filtered_df.to_csv("At-Risk.csv", index=False)
