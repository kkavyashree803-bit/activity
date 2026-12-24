class box:
    var=100
    def f1(self):
        print(self.var)
obj1=box()
obj2=box()
obj1.var=200
print(obj2.f1())
#--------------------------------------------------
class box:
    def f1(self,a1):
        self.var=a1
    def f3(self):
        return self.var
obj1=box()
obj2=box()
obj1.f1("data1")
obj2.f1("data3")
print(obj2.f3())
#------------------------------------------------------------
class vendorinfo:
    name=""
    GST=" "
    place=" "
    contact=" "
    def f(self,a1,a2,a3,a4):
        self.name=a1
        self.GST=a2
        self.place=a3
        self.contact=a4
    def f2(self):
        print("vendor detials:{}".format(self.name))
        print("-"*50)
        print("name:{}\tGST:{}\nplace:{}\tcontact:{}".format(self.name,self.GST,self.place,self.contact))
        print("-"*50)
    def f3(self,a1):
        self.place=a1
obj1=vendorinfo()
obj1.f("xyz","GST-001","city-1",1234567890)
print(obj1.f2())
#------------------------------------------------------------------------------------------------------------------
class fsinfo:
    __fstype="ext"
    __findex=0
    def __init__(self,a1,a2):
        self.__fstype=a1
        self.__findex=a2
    def f2(self):
        print(self.__fstype,self.__findex)
obj1=fsinfo("ext",1001)
print(obj1.f2())
obj2=fsinfo("exfs",1002)
print(obj2.f2())
obj3=fsinfo("btefs",1003)
print(obj3.f2())
obj4=fsinfo("ntfs",1004)
print(obj4.f2())
#----------------------------------------------------------------------------------------------------------------
class box:
    def __init__(self,a):
        self.a=a
    def __str__(self):
        return self.a.upper()
obj=box("hello")
print(str(obj))
#------------------------------------------------------------------------------------------------------------
class p1:
    port=8080
    server="httpd"
class p2:
    port=5000
    p=p1.port
    user="userA"
obj=p2()
print(obj.p,obj.port)
#-----------------------------------------------------------------------------------------------------------
class a:
    fname="Krosum"
class b(a):
    lname="labs"
obj=b()
print(obj.fname+obj.lname)
#------------------------------------------------------------------------------------------------------
class a:
    cost=1000
class b(a):
    cost=2000
    c=a.cost
obj=b()
print(obj.c+obj.cost)
#---------------------------------------------------------------------------------------------------------
class a:
    def __init__(self,a1,a2):
        self.a1=a1
        self.a2=a2
class b(a):
    def f1(self):
        return self.a1+self.a2
obj=b(10,20)
r1=obj.f1()
obj1=b("a","b")
r2=obj1.f1()
print(r2+str(r1))
#--------------------------------------------------------------------------------------------------------
class a:
    def f2(self):
        print("class-a")
class b:
    def f2(self):
        print("class-b")
class c(a,b):
    def f2(self):
        print("class-c")
        super(c,self).f2()
obj=c()
obj.f2()
#--------------------------------------------------------------------------------------------------------
class sheet1:
    name="scales"
class sheet2(sheet1):
    name="prod"
    s=sheet1.name
class sheet3(sheet2):
    name="crm"
    p=sheet2.name
class sheet4(sheet3):
    name="qa"
    c=sheet3.name
obj=sheet4()
print(obj.name)
print(obj.s,obj.p,obj.c)
#------------------------------------------------------------------------------------------------------
class enrollment:
    name=""
    dept=""
    def f1(self,a1,a2):
        self.name=a1
        self.dept=a2
    @classmethod
    def f2(cls,a1):
        cls.place=a1
    def f3(self,a1):
        self.place=a1
    def f4(self):
        print(self.name,self.dept,self.place)
obj1=enrollment()
obj1.f1("arun","scales")
obj2=enrollment()
obj2.f1("vijay","prod")
obj3=enrollment()
obj3.f1("anu","hr")
enrollment.f2("city")
obj1.f3("delhi")
obj2.f3("mumbai")
obj3.f3("bangalore")
obj1.f4()
#-----------------------------------------------------------------------------------------
class filesystem:
    def __init__(self,fstype,fmount):
        self.fstype=fstype
        self.fmount=fmount
    @property
    def f1(self):
        return self.fstype,self.fmount
    @f1.setter
    def f1(self,a1):
        self.fmount=a1
obj=filesystem("xfs","/d1")
t=obj.f1
print("filesystem type:{}\t mount point:{}".format(t[0],t[1]))
obj.f1="/media/run"
t=obj.f1
print("filesystem type:{}\t mount point:{}".format(t[0],t[1]))
#-------------------------------------------------------------------------------------
class box:
    def f1(self,a1=0,a2=0):
        return a1+a2
obj=box()
print(obj.f1())
print(obj.f1(10))
print(obj.f1(10,20))
#---------------------------------------------------------------------------------------
L=["d1","d2","d3","d4","d5"]
Lobj=iter(L)
while(True):
    try:
        r=next(Lobj)
        print(r)
    except StopIteration:
        break
#--------------------------------------------------------------------------------------
def f1(a):
    b=a+a
    def f2():
        return b+b
    return f2
rv=f1(10)
print(rv())
del(f1)
print("-->",rv())