import pandas as pd
import numpy as np

data = {
    "name": ['Nadish', 'hussain', 'langah', 'baloch'],
    "age": [20, 30, 40, 50],
    "salary": [1000, 2000, 3000, 4000]
}

df = pd.DataFrame(data)
print("sample data")
print(df)

# SINGLE COLUMN - Corrected
name = df['name']  # Using square brackets []
print("\nSingle column (name):")
print(name)

# MULTIPLE COLUMNS - Corrected
subset = df[["name", "age"]]  # Double square brackets, colon not needed
print("\nMultiple columns (name and age):")
print(subset)

# CONDITIONS - Corrected
# Note: df already exists, don't redefine it
Hsalary = df[df["salary"] > 1000]  # Square brackets for condition
print("\nSalary > 1000:")
print(Hsalary)

# FILTER WITH MULTIPLE CONDITIONS - Corrected
# Need parentheses around each condition and use & operator
filtered = df[(df["salary"] > 1000) & (df["age"] < 40)]  # age < 40 to get results (age < 10 would return empty)
print("\nSalary > 1000 AND Age < 40:")
print(filtered)

# ADDITIONAL EXAMPLES
print("\n" + "="*50)
print("Additional useful examples:")

# OR condition (| operator)
or_filter = df[(df["salary"] > 3000) | (df["age"] < 25)]
print("Salary > 3000 OR Age < 25:")
print(or_filter)

# Using query() method
query_filter = df.query("salary > 1000 and age < 40")
print("Using query() method:")
print(query_filter)

# isin() method for multiple values
names_filter = df[df["name"].isin(["Nadish", "baloch"])]
print("\nNames in specific list:")
print(names_filter)