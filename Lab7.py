import pandas as pd
d=pd.read_csv("Social_Network_Ads.csv")
a=d["Age"]
n=d["Gender"]
d=d["EstimatedSalary"]

import numpy as np
data=np.array(d)
min=np.min(data)
max=np.max(data)
range=max-min
min_max_scaled=(data-min)/range

da=np.array(a)
min=np.min(da)
max=np.max(da)
range=max-min
min_max_scaled_ag=(da-min)/range

# print("Before Age & Gender = " ,data,da)
# print("After Age & Gender = " ,min_max_scaled_ag,min_max_scaled)

n=n.map({'Male':1,'Female':0})
# d=pd.read_csv("Social_Network_Ads.csv")
# d['Gender']=d["Gender"].apply(lambda x=1 if x='Male' else 2)

# ge=np.asarray(n)
# v=len(ge)
# for i in range(0,v):
#     if ge[i] == 'Female':
#         ge[i]=1
#     else:
#         ge[i]=0

print(n)

