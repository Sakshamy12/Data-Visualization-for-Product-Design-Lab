import pandas as pd

df = pd.read_csv("Mall_Customers.csv") 

df = df[["Gender", "Age", "Annual Income (k$)", "Spending Score (1-100)"]]

Spending_Score_Threshold = 70 
filtered_df = df[df["Spending Score (1-100)"] < Spending_Score_Threshold]

print(filtered_df) 

filtered_df.to_csv("High_Spender_List.csv", index=False)
