#python
print("ONE")
print("TWO")
#print ("THREE") <===single line comment
print("FOUR")
#---------------------------------------------------------------------------
#numbers -imt,float,complex
Fname="/var/log/repo.log"
count=56
f=1.34
print(Fname,type(Fname))
print(count,type(count))
print(f,type(f))
#-------------------------------------------------------------------------------
a=10
b=20
c=45
d=343.56
print(a,b,c,d)
print(type(a))
print(type(d))
print(10+20)
print(10-4)
print(10*5)
print(10/5)
print(10%4)
print(2**3)
print(2**5)
print(3**4)
print(45//5)
v=10+5j
print(v,type(v))
#---------------------------------------------------------------------------------------

#string
print(type("sd@+ "))
print(type(""))
#--------------------------------------------------------------
a="welcome"
print(a[0])
print(a[-1])
#-----------------------------------------------------------
a="welcome to python"
print(len(a))
print(a[0])
print(a[5:9])
print(a[5:])
print(a[:5])
#-----------------------------------------------------------------
a="python"
b="programming"
print(a+b)
print("a"+str(5))
print(str(10)+str(20))
print("-"*50)
#------------------------------------------------------------------
s="welcome"
print(s.upper())
print(s.lower())
#------------------------------------------------------------------
b='''
unix
linux
winx
sunos
'''
print(b)
#------------------------------------------------------------------------------
eid=1345
ecost=23232.45
ename="kavya"
print("emp id is:",eid)
print("emp cost is:",ecost)
print("emp name is:",ename)
print("emp id is:%d"%(eid),"emp cost is:%f"%(ecost),"emp name is:%s"%(ename))
#-----------------------------------------------------------------------------
print(ord("a"))
print(chr(97))
c="abc"
for var in c:
    print(var)
    print(ord(var))
#-----------------------------------------------------------
a1=10
b1=20
print(float(a1))
print(str(b1))
#---------------------------------------------------------
print("msg1")
print("msg2")
name2=input("enter your name")
print("hello..{}".format(name2))
#-----------------------------------------------------------------
print(3.456>3.3)
print(5>=5)
print("root" !="Root")
#-------------------------------------------------------------------------
user = "root"
print(user != "Root")
#------------------------------------------------------------------------
name10 = input("enter your name")
print(len(name10) == 0)
#----------------------------------------------------------------------------
port =567
print(port>500 and port <600)
var="bash"
print(var=="ksh" or var=="bash")
#---------------------------------------------------------------------------
print("e" in "hii")
print("e" not in "hii")
#----------------------------------------------------------------------------
name="root"
if(name=="root"):
    print("success")
name=input("enter a login name:")
if(name=="root"):
    print("success")
else:
    print("failed")
if("e" in "hello"):
    print("char e is present")
else:
    print("char is not present")
#-------------------------------------------------------------------------
name="root"
if(name=="root"):
    print("matched-1")
elif(name=="userB"):
    print("matched=2")
elif(name=="userC"):
    print("matched-3")
elif(name=="root"):
    print("matched=4")
else:
    print("not matched")
#-----------------------------------------------------------------------
fname1=input("enter filename:")
if(fname1=="p1"):
    size=int(input("enter {} file size".format(fname1)))
    if(size>500 and size<600):
        print("filename:{}\t filesize:{}".format(fname1,size))
    else:
        print("size is not within range")
else:
    print("sorry file name p1 is not matched")
#--------------------------------------------------------------------------
i=0
while(i<5):
    print("test server:{}".format(i))
    i=i+1
#----------------------------------------------------------------------------
k="welcome"
for var in k:
    print("test message:{}".format(var))
for var in "abcde":
    if(var=="c"):
        break
    else:
        print(var)
for var in "abcde":
    if(var=="c"):
        continue
    else:
        print(var)
#-----------------------------------------------------------------------------
L=[]
print(type(L),len(L))
#---------------------------------------------------------------
L=[100,4.56,"data",b"abc",True,None,4+5j]
print(type(100))
print(type(L),len(L))
print(L[0])
#-----------------------------------------------------------------
L=[100,20,30,"data",100,10]
print(len(L))
#---------------------------------------------------------------
L[1]=10
print(L)
#---------------------------------------------------------------------
L=[100,200,"welcome","program","java",1.45]
for var in L:
    print(var)
print(L[1])
#------------------------------------------------------------------
Fnames=["p1.log","p2.log","p3.log","p4.log","p5.log"]
"px.log" in Fnames
if "p3.log" in Fnames:
    print("yes file p3.log is exists")
else:
    print("sorry file p3.log is not exists")
#----------------------------------------------------------------
L=[]
L.append("d1")
L.append("d2")
L.insert(0,"d3")
L
L=[100,200,30,40,"d1","d2","d3",10.45]
print(len(L),L)
del(L[5])
print(L.pop())
print(L.pop(5))
print(L.sort(key=str,reverse=True))
#-----------------------------------------------------------------
s="m101,rapidi,0.001,17.12,2026"
s=s.split(",")
print(s)
#-----------------------------------------------------------------
t=(10,2.45,"data1","data2")
print(t[1],type(t),len(t))
for var in t:
    print(var)
print("data1" in t)
#----------------------------------------------------------------
emp={"ename":"kavya","eid":12,"ecost":13456.64}
print(emp)
print(emp["ename"])
emp ["ename"]="chandu"
print(emp)
del(emp["ecost"])
print(emp)
d={1:"a",2:"b"}
print(d)
for var in emp:
    print(var)
for var in emp:
    print(emp[var])
for var in emp:
    print(var,emp[var])
d.setdefault("k1",12)
print(d)
d.get("k1")
print(d)
print("k1" in d)
d.pop("k1")
print(d)
for var in d.keys():
    print(var,d[var])
for var in d.values():
    print(var)
#------------------------------------------------------------------
s={"k1","k2",10,20,"k1","k2",10,20,30}
print(type(s),len(s))
print(s)
s.add("ke")
print(s)
L=["k8"]
L.append("p1.log")
L.append("p2.log")
print(L)
s.update(L)
print(s)
s.remove("k2")
print(s)
print("k2" in s)
for var in s:
    print(var)
s1={"d1","d2","d3","d4"}
s2={"d4","d5","d3","d3"}
print(s1|s2)
print(s1&s2)
print(s1.difference(s2))
print(s1^s2)
#--------------------------------------------------------------------
for v in range(5):
    print(v)
for v in range(5,15):
    print(v)
for v in range(5,15,3):
    print(v)
#------------------------------------------------------------------
f=open("D:\\text1.txt","r")
print(f.read())
print(f.readline())
print(f.readlines())
L=f.readlines()
f.close()
print(L)
#---------------------------------------------------------------------
f=open("D:\\text1.txt")
h=open("E:\\text2.txt","w")
s=f.read()
h.write(s)
f.close()
h.close()
h=open("E:\\text2.txt")
s=h.read()
h.close()
print(h)
#----------------------------------------------------------------------
h=open("E:\\text2.txt","w")
h.write("this is text message")
h.close()
f=open("E:\\text2.txt")
print(f.read())
#------------------------------------------------------------
import time
def f1():
    print("this is f1 block")
    time.sleep(2)
    print("exit from f1 block")
print("this is main section-1")
f1()
time.sleep(3)
print("this is main section-2")    
#-------------------------------------------------------------
def f1():
    print("filesystem details")
    print("file information")
    f2()
    print("exit from f1 block")
def f2():
    print("process block")
    print("process ctrl block struct")
    print("exit from f2 block")
print("--main code--")
f1()
print("--------exit frm main code--------")    
#----------------------------------------------------------------
def f1(a1,a2):
    print(a1,type(a1))
    print(a2,type(a2))
f1(10,20)
f1(100,10.00)
f1("",[])
#------------------------------------------------------------------
def f2(a1=100,a2=200):
    print(a1,a2)
f2()
f2("userA","/bin/bash")
#-----------------------------------------------------------------
def f2(a1,a2,a3,b1=100,b2=200):
    print("hello")
def f4(k,v=None):
    print(k,v)
f4("k1","k2")
#----------------------------------------------------------------
def display(a1,a2=200,*a3,**a4):
    print(a1)
    print(a2)
    print(a3)
    print(a4)
display("a")
display("a","test1")
display("a","test1","test2","test3","test4")
display("a","test1","test2","test3","test4",user="root",passswd=12345,port=80)
#------------------------------------------------------------------------------
def f2():
    global v1,v2,v3
    v1=100
    v2=200
    v3=300
    v4=400
    v5=500
    print(v1,v2,v3,v4,v5)
f2()
print("main section:{}".format(v1))
def f2():
    print("main f2 function:{}".format(v1))
f2()
def f3():
    v1=456
    return v1
rv=f3()
print(rv)
#--------------------------------------------------------------------------
v=-5
try:
    if v<0:
        raise ValueError("give number is less than zero")
except ValueError as eobj:
    print(eobj) 
#--------------------------------------------------------------------------
f=lambda a1,b1:a1+b1
print(f(10,20))
def f5(a):
    return a+100
f1=lambda a:f5(a)
print(f1(10))
#-------------------------------------------------------------------------
print([var+100 for var in range(5)])
#-------------------------------------------------------------------------
pcost={"product1":100,"product2":200,"product":450}
rate=0.12
for k,v in pcost.items():
    print(k,v*rate)
updated_value={k:v*rate for k,v in pcost.items()}
print(updated_value)
#------------------------------------------------------------------------
L=[10,20,30,40,50]
import functools
print(functools.reduce(lambda a,b:a+b,L))
