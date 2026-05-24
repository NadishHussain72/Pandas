import pandas as pd
import numpy as np

df = pd.read_csv(r'C:\Users\Dell\Desktop\Python\Dataread\datasample.csv', encoding='latin1')
print(df)
df.to_csv(r'C:\Users\Dell\Desktop\Python\Datawrite\datasample.csv', index=False)