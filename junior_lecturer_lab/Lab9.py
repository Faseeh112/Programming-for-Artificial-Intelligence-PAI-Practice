import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("titanic_toy.csv")
print(df)

data=df.dropna(axis=0)
print(data)

data.to_csv("titanicdropna.csv")
# print(np.asarray(df.iloc[:,:-1]))


plt.scatter(np.asarray(df.iloc[:,0]),np.asarray(df.iloc[:,1]),label="Before")
plt.title("Before")
plt.grid()
plt.show()

# print(np.asarray(data.iloc[:,:2]))
plt.scatter(np.asarray(data.iloc[:,0]),np.asarray(data.iloc[:,1]),label="After")
plt.title("After")
plt.grid()
plt.show()