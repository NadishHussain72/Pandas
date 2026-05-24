import pandas as pd
import numpy as np
data = {
    "name": ['Nadish', None, 'langah', 'baloch'],
    "age": [20, None, 40, 50],
    "salary": [1000, None, 3000, 4000]
}

df = pd.DataFrame(data)

df["age"].fillna(df["age"].mean() , inplace=True)
print(df)