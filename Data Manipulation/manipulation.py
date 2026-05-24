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

#adding colunn
#ind,clumn name, data
df["score"] = [10, 15, 20, 25]
print(df)

#inserting data

df.insert(0, "employeeid", [0, 1, 2, 3])
print(df)

#update
df.loc[0,"score"]=5
print(df)

df["salary"] = df["salary"] * 1.05
print (df)

#removing colum
df.drop(columns=["score"], inplace=True)
print(df)