import pandas as pd

with open("2026-01.txt", "r") as f:
    input = f.read().split("\n")

series = pd.Series(data=input,dtype=int)

print(series)

counts = series.value_counts()

print(counts)

print(counts[:3].index)

result = 1
for nr in counts[:3].index:
    result *= nr

print(result)

### Part 2

print(counts[-3:].index)

result2 = 1
for nr in counts[-3:].index:
    result2 *= nr

print(result2)