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
print(df.describe())
print("shaope of data set:")
print(df.shape)
print("column of data set:")
print(df.columns)