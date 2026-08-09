import pandas as pd
import numpy as np
import matplotlib as matplot
data=pd.read_csv("C:/Users/vashi/OneDrive/Documents/data analyst excels file/genz_social_media_usage_1M.csv")
df=pd.DataFrame(data)
 #print(df.head)
print(df.isnull().sum())
df['night_user'] = df['night_usage'].map({1: 'Yes', 0: 'No'})
df.to_csv("C:/Users/vashi/OneDrive/Documents/data analyst excels file/genz_social_media_usage_1M.csv",index=False)
