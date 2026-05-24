import pandas as pd

Series1 = pd.Series(data = [1, 2, 3, 4], index = ['a', 'b', 'c', 'd'])
Series2 = pd.Series({'c': 10, 'd': 20, 'e': 30, 'f': 40 })

print("Series 1: ")
print(Series1)

print("Series 2: ")
print(Series2)

print("Series 1 + Seres 2: " )
print(Series1 + Series2)