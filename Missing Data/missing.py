import pandas as pd
import numpy as np

data = {
    "name": ['Nadish', None, 'langah', 'baloch'],
    "age": [20, None, 40, 50],
    "salary": [1000, None, 3000, 4000]
}

df = pd.DataFrame(data)
print("sample data")
print(df.isnull())
print(df.isnull().size)
