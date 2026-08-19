class Employee:
    # def __int__(self):
    #     fname=''
    #     lname=''
    #     Age=0

    # def __init__(self,fname,lname,Age):
    #     self.fname=fname
    #     self.lname=lname
    #     self.Age=Age
    def displr(self):
        return self.fname+" "+self.lname
    def displ(self):
        print(self.fname+" "+self.lname)
    # def __init__(self, *s):
    #     self.fname = s[0]
    #     self.lname = s[1]
    #     self.Age = s[2]

    def __init__(self,s):
        s=s.split(" ")
        self.fname = s[0]
        self.lname = s[1]
        self.Age = s[2]

    # def __init__(self,a,b,c=20):
    #     self.fname = a
    #     self.lname=b
    #     self.Age=c

e=Employee('Ahmed khan 22')
print(e.displr())
print(e.displ())