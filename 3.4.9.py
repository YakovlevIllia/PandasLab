import pandas as pd

df = pd.read_csv("experiment_data.csv")
result = df.query("temp_C > 23").sort_values(by="velocity_mps", ascending=False).head(3)
print(result)