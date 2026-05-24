import pandas as pd
import numpy as np

data = {  
    "time": [1, 2, 3, 4],  
    "value": [10, None, 20, None]  
}
df = pd.DataFrame(data)  
print("Original DataFrame:")
print(df)


df["value"] = df["value"].interpolate(method='linear')
print("\nDataFrame after linear interpolation:")
print(df)