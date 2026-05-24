import pandas as pd
weather = {
"day": ["Mon", "Tue", "Wed", "Thu",
"Fri"],
"temperature_C": [12, 15, 14, 18, 16]
}

DF = pd.DataFrame(weather)
print("Starting dataframe: ")
print(DF)

DF["temperature_F"] = DF["temperature_C"] * 9 / 5 + 32

print ("DataFrame with temp (Farengheit): ")
print(DF)

DF = DF.rename(columns={"temperature_C": "temp_C"})

print("DataFrame after renaming the column: ")
print(DF)