import pandas as pd
import numpy as np 
data={
    "name":['nadish','hussain','langah'],
    "age" :[12,40,10],
    "salary":[40,20,70]

}
df=pd.DataFrame(data)
df_group = df.groupby("age")["salary"].sum()
print(df_group)