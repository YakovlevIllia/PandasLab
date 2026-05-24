import pandas as pd
expenses = pd.read_csv("expenses.csv")

print("Starting DataFrame: ")
print(expenses)

food_mean = expenses["food"].mean()

expenses["food"] = expenses["food"].fillna(food_mean)

print("DataFrame after  filling gaps: ")
print(expenses)

expenses.to_excel("expenses_excel.xlsx", index = False)