import pandas as pd
import numpy as np 
data={
    "name":['nadish','hussain','langah'],
    "age" :[12,40,10],
    "salary":[40,20,70]

}
df=pd.DataFrame(data)
print(pd)
df_sorted = df.sort_values(by=["age", "salary"], ascending=True)
print(df_sorted)