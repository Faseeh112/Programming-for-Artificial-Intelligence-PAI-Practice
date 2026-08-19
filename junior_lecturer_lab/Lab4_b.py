import matplotlib.pyplot as plt
import numpy as np

x=[10,24,40,60,76,90,105,135]
y=[8,15,30,50,95,110,120,140]
la=[1,3,5,7,9,11,13,15]
l= np.arange(len(la))
width=0.35
fig, ax = plt.subplots()
r = ax.bar(l-width/2,x,width,label='India',color="orange")
r1= ax.bar(l+width/2,y,width,label='Pakistan',color="green")
ax.set_xticks(l)
ax.set_xticklabels(la)
plt.ylabel("Score")
plt.xlabel("Over")
ax.legend()
plt.show()