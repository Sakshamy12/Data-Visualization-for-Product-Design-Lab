import pandas as pd

df = pd.read_csv("StudentsPerformance.csv") 

df = df[["gender", "math score"]] 

threshold = 50 
filtered_df = df[df["math score"] < threshold] 

print(filtered_df) 
