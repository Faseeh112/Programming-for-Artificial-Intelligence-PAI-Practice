import pandas as pd
d=pd.read_csv("Social_Network_Ads.csv")
a=d["Age"]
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

import matplotlib.pyplot as plt
plt.scatter(da,data)
plt.xlabel("Age")
plt.ylabel("EstimatedSalary")
plt.legend()
plt.show()
plt.scatter(min_max_scaled_ag,min_max_scaled)
plt.xlabel("Age")
plt.ylabel("EstimatedSalary")
plt.legend()
plt.show()