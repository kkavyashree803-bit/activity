class box:
    var=100
print(box.var)
#--------------------------------------------------------
class box():
    var=100
obj=box()
print(obj.var)
obj1=box()
print(obj1.var)
#------------------------------------------------------
class student:
    name="abc"
    USN="12b"
print(student.name)
student.USN="12a"
print(student.USN)
#---------------------------------------------------------
class student:
    name=" "
    Usn=""
print(student.name,student.Usn)
obj1=student()
obj1.name="arun"
obj1.Usn="12a"

obj2=student()
obj2.name="vijay"
obj2.Usn="12a"

obj3=student()
obj3.name="anu"
obj3.Usn="12c"

print(obj1.name,obj2.name,obj3.name)
#-----------------------------------------------------------------
class box:
    var=100
    def v(self,a):
        print(self.var)
        self.var=a
obj1=box()
print(obj1.var)
obj1.v("data1")
print(obj1.var)
#----------------------------------------------------------------------------------------
class student:
    __name=""
    __usn=""
    __age=0
    def f1(self,a1,a2,a3):
        self.__name=a1
        self.__usn=a2
        self.__age=a3
    def f2(self):
        print("name:{}\tusn:{}\nage:{}".format(self.__name,self.__usn,self.__age))
obj=student()
obj.f1("kavya","001",19)
print(obj.f2())
#-----------------------------------------------------------------------------------------
class box:
    __v1=0
    __v2=0
    def __init__(self,a1,a2):
        self.__v1=a1
        self.__v2=a2
        print("constructor call")
    def f1(self):
        print(self.__v1,self.__v2)
obj=box(100,200)
print(obj.f1())
#-----------------------------------------------------------------------------------------
class db:
    def f1(self,a1,a2,a3,a4):
        self.__db=a1
        self.__user=a2
        self.__passwd=a3
        self.__table=a4
    def f2(self):
        print("query process 1")
    def f3(self):
        print("query process 2")
obj=db()
print(obj.f1("mysql","root","password","emp"))
print(obj.f2())
print(obj.f3())
#-----------------------------------------------------------------------------------------
class p1:
    port=8000
    server="httpd"
    app="app-1"
class p2(p1):
    user="userA"
    user_id=1001
obj2=p2()
print(obj2.port,obj2.user)
#----------------------------------------------------------------------------------------
#ovrridding
class enrollment:
    def display(self):
        print("enrollment process-1")
class person(enrollment):
    def display(self):
        print("enrollment process-2")
obj=person()
obj.display()
obj.display()
#-------------------------------------------------------------------------------------
#avoid overriding
class enrollment:
    def display(self):
        print("enrollment process-1")
class person(enrollment):
    def display(self):
        print("enrollment process-2")
        enrollment.display(self)
obj=person()
obj.display()
#----------------------------------------------------------------------------------------
#avoid overriding using super method
class enrollment:
    def display(self):
        print("enrollment process-1")
class person(enrollment):
    def display(self):
        print("enrollment process-2")
        super(person,self).display()
obj=person()
obj.display()
#--------------------------------------------------------------------------------------
class fsinfo:
    fstype="ext"
    user="root"
class sysinfo:
    kernel="linux"
    version=2.6
class info(fsinfo,sysinfo):
    pass
obj=info()
print(obj.fstype,obj.user)
print(obj.kernel,obj.version)
#--------------------------------------------------------------------------------------
#multi level
class version1:
    product_name="test_app1"
    count=0
    def f1(self):
        print(self.product_name)
        self.count=self.count+1
class version2(version1):
    cost=12345.67
    def f2(self):
        print(self.cost)
        self.count=self.count+1
class version3(version2):
    authors=["mr.vishnu","mr.john"]
    def f3(self):
        print("authors details:")
        print(self.authors)
obj=version3()
obj.f1()
obj.f2()
obj.f3()
#-------------------------------------------------------------------------------------------------------------
class a:
    pass
class b:
    pass
class c(a,b):
    pass
print(c.mro())
print(c.__mro__)
#--------------------------------------------------------------------------------------------------------------
def f1():
    def f2():
        def f3():
            print("app1")
        def f4():
            print("app2")
        def f5():
            print("app3")
        f3()
        f4()
        f5()
    return f2
r=f1()
print(r())
#------------------------------------------------------------------------------------------------------------
#update one more
def f1(a):
    def f2():
        def f3():
            print("app1")
        def f4():
            print("app2")
        def f5():
            print("app3")
        f3()
        f4()
        f5()
        a()
    return f2
def f6():
    print("app-4")
r=f1(f6)
print(r())
#----------------------------------------------------------------------------------------------------
#using decorator method
def f1(a):
    def f2():
        def f3():
            print("app1")
        def f4():
            print("app2")
        def f5():
            print("app3")
        f3()
        f4()
        f5()
        a()
    return f2
@f1
def f6():
    print("app-4")
print(f6())
#-----------------------------------------------------------------------------------------
def f1(a):
    def f2():
        print("app-1")
        print("app-2")
        a()
    return f2
@f1
def fx():
    print("fx oeration")
print(fx())
@f1
def fy():
    print("fy operation")
print(fy())
#-------------------------------------------------------------------------------------------------
class box:
    @classmethod
    def f1(cls):
        print("this is classmethod")
        print(cls)
        cls.v1=100
box.f1()
print(box.v1)
#-------------------------------------------------------------------------------------------------------
class box:
    @classmethod
    def f1(cls,a=0):
        cls.port=a
box.f1(1004)
print(box.port)
#------------------------------------------------------------------------------------------------------
#classmethod
class box1:
    bname="b1"
    bsize=100
    @classmethod
    def f1(cls):
        print(cls.bname,cls.bsize)
    @classmethod
    def f2(cls,a1,a2):
        cls.bname=a1
        cls.bsize=a2
box1.f1()
box1.f2("b2",200)
box1.f1()
#------------------------------------------------------------------------------------------------------
#instance method
class box1:
    def f1(self):
        print(self.bname,self.bsize)
    def f2(self,a1,a2):
        self.bname=a1
        self.bsize=a2
obj1=box1()
obj1.f2("b1",100)
obj1.f1()
obj2=box1()
obj2.f2("b2",200)
obj2.f1()
#------------------------------------------------------------------------------------------------------
class box:
    def f1(self):
        print("instance method")
    @classmethod
    def f2(cls):
        print("class method")
    @staticmethod
    def f3():
        print("static method")
box.f3()
#---------------------------------------------------------------------------------------------------------
class emp:
    def __init__(self,name):
        self.name=name
    def f1(self):
        print("getting emp name")
        return self.name
    def f2(self,a1):
        print("setting name")
        self.name=a1
    def f3(self):
        print("deleting name")
        del(self.name)
    rv=property(f1,f2,f3)
obj=emp("arun")
print(obj.rv)
obj.rv="vijay"
print(obj.rv)
obj.rv="paul"
print(obj.rv)
del(obj.rv)
#--------------------------------------------------------------------------------------------
class emp:
    def __init__(self,name):
        self.name=name
    @property
    def f1(self):
        print("getting value")
        return self.name
    @f1.setter
    def f1(self,a1):
        print("setting value")
        self.name=a1
    @f1.deleter
    def f1(self):
        print("deleter")
        del(self.name)
obj=emp("arun")
print(obj.f1)
obj.f1="vijay"
print(obj.f1)
del(obj.f1)
#-----------------------------------------------------------------------------------
s="abc"
obj=iter(s)
print(next(obj))
print(next(obj))
print(next(obj))
#--------------------------------------------------------------------------------------
s="abc"
obj=iter(s)
for var in obj:
    print(var)
#---------------------------------------------------------------------------------------
s="abc"
sobj=iter(s)
print(sobj.__next__())
print(sobj.__next__())
print(sobj.__next__())
#----------------------------------------------------------------------------------------
def f3():
    a=100
    yield a+100
    a=50
    yield a+10
    print("hello")
    yield "python","generator","block"
    yield "dir",["f1","f2"],["f3","f4","f5"]
    print("test1")
    print("test2")
    yield 10
obj=f3()
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
for var in obj:
    print(var)
#----------------------------------------------------------------------------------------
print(type((var+100 for var in range(5))))
#---------------------------------------------------------------------------------------
g=(var+100 for var in range(5))
for var in g:
    print(var)
#--------------------------------------------------------------------------------------
def f1(a):
    def f2(b):
        return a+b
    return f2
r=f1(10)
print(r(20))
print(r.__closure__[0].cell_contents)