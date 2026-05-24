import pandas as pd
import numpy as np

df1 = pd.DataFrame({
    'employee_id': [1, 2, 3, 4],
    'name': ['Nadish', 'Hussain', 'Langah', 'Baloch'],
    'department': ['IT', 'HR', 'IT', 'Finance']
})

df2 = pd.DataFrame({
    'employee_id': [1, 2, 3, 5],
    'salary': [50000, 60000, 70000, 80000],
    'city': ['New York', 'Boston', 'Chicago', 'Miami']
})

print("DataFrame 1:")
print(df1)
print("DataFrame 2:")
print(df2)

inner_merge = pd.merge(df1, df2, on='employee_id')
print("INNER MERGE (only matching employee_id):")
print(inner_merge)

left_merge = pd.merge(df1, df2, on='employee_id', how='left')
print("LEFT MERGE (all from df1):")
print(left_merge)


right_merge = pd.merge(df1, df2, on='employee_id', how='right')
print("RIGHT MERGE (all from df2):")
print(right_merge)

outer_merge = pd.merge(df1, df2, on='employee_id', how='outer')
print("OUTER MERGE (all keys from both):")
print(outer_merge)