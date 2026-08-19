# d={'name':'null','quantities':0}
def Add(l):
    d = {'name': 'null', 'quantities': 0}
    a=len(l)
    print("Enter Product name = ",end="")
    d['name']=input()
    d['quantities']=int(input("Enter quantity = "))
    l[a]=d
def Updat(l):
    a=len(l)
    b=input("Enter Product name = ")
    chk=False
    for i in range(0,a):
        d=l[i]
        if(d['name']==b):
            chk=True
            d['quantities']=int(input("Enter update quantity = "))
            print("Successfully Updates")
    if(chk==False):
        print("Product not exist")
def display(l):
    a=len(l)
    for i in range(0,a):
        d=l[i]
        print("\tProduct = ",d['name']," , Quantity = ",d['quantities'])

def Purchase(l):
    a=input("Enter product name = ")
    b = int(input("Enter product Quantity = "))
    c=False
    ch=False
    z=len(l)
    for i in range(0,z):
        d=l[i]
        if(d['name']==a):
            c=True
            if(d['quantities']>=b):
                d['quantities'] = d['quantities']-b
                ch=True
                print("Successfully Purchase")
                return
    if(c==False):
        print("Product not Exist")
        return
    if(ch==False):
        print("Quantity not Exist")


l={}
while(True):
    choice=int(input("Enter 1 for Add\nEnter 2 for update quantity of existing product\nEnter 3 for display\nEnter 4 for purchase = "))
    if(choice==1):
        Add(l)
    elif(choice==2):
        Updat(l)
    elif(choice==3):
        display(l)
    elif (choice == 4):
        Purchase(l)
    else:
        print("Wrong choice")