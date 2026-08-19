import matplotlib.pyplot as plt
import numpy as np

# x=[45,64,33,76,34]
# y=[40,34,33,43,23]
# z=[1,2,3,4,5]
# plt.plot(z,x,color="blue",label="Average")
# plt.plot(z,y,color="red",label="Gain")
# plt.legend()
# plt.show()

# marks = {
#     '2022-Arid-3938': [80, 40, 60, 90, 35, 79],
#     '2022-Arid-4041': [70, 50, 56, 59, 45, 29],
#     '2022-Arid-4195': [20, 30, 16, 39, 95, 99]
# }
# total=len(marks)
# markT=[]
# ave=0
# for i in marks.values():
#     # print(i)
#     a=0
#     for j in range(len(i)):
#         a=a+i[j]
#         ave+=i[j]
#     markT.append(a)
# ave=ave/total
# # print(ave)
# # print(markT)
# la=[]
# for i in marks:
#     la.append(i)
# # print(la)
# l= np.arange(len(la))
# width=0.3
# fig, ax = plt.subplots()
# r = ax.bar(l-width/2,markT,width,label='Gain marks')
# r1= ax.bar(l+width/2,ave,width,label='Average marks')
# ax.set_xticks(l)
# ax.set_xticklabels(la)
# ax.legend()
# plt.show()