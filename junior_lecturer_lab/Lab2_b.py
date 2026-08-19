# a=int(input("Enter number ="))
# a=a+1
# for i in range(1,a,1):
#     z=a-i
#     for j in range(z):
#         print(" ",end="")
#     for k in range(0,i):
#         print("*",end="")
#     print()

a=int(input("Enter number ="))
v=a*2
a=a+1
z=a-2
for i in range(1,v,2):
    for k in range(z):
        print(" ",end="")
    for j in range(0,i):
        print("*",end="")
    z=z-1
    print()
z=1
v=v-4
for i in range(v,-1,-2):
    for k in range(z):
        print(" ",end="")
    for j in range(0,i+1):
        print("*",end="")
    z=z+1
    print()

# a=int(input("Enter number = "))
# v=a-1
# a=a*2
# for i in range(1,a,2):
#     if v>0:
#         for j in range(v,0,-1):
#             print(" ",end="")
#     for k in range(0,i):
#         print("*",end="")
#     v=v-1
#     print()