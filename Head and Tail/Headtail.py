import pandas as pd
import numpy as np

df=pd.read_csv(r'C:\Users\Dell\Desktop\Python\datasample.csv')
print("Printing the First 10 Rows:")
print(df.head(10))

print("printing the last 10 rows:")
print(df.tail(10))
