#activity
print("hello world")
#-----------------------------------------------------------------
print("ONE")
'''
print("two")
'''
print("end")
#------------------------------------------------------------------
filename="p1.py"
filesize="300kb"
fileindexnumber = 1001
print(filename,filesize,fileindexnumber)
print(type(filename),type(filesize),type(fileindexnumber))
#-------------------------------------------------------------------
v1=10
v2=1.0
v3=1.2+1j
v4=True
v5=""
print(type(v1),type(v2),type(v3),type(v4),type(v5))
#----------------------------------------------------------------------
s1="root:x:bin:bash"
print(s1[3])
print(s1[-1])
print(s1[-4:])
print(s1[:3])
#---------------------------------------------------------------------
s2="this is sample test report"
print(s2[5])
print(s2[8:14])
#---------------------------------------------------------------------
s4='hello'
print(s4.lower())
print(s4.upper())
#----------------------------------------------------------------------
s5="python "
print(s5.strip())
#-----------------------------------------------------------------------
s6="programming:"
print(s6.strip(":"))
#----------------------------------------------------------------------
s7="\tdata\t"
print(s7.strip())
#----------------------------------------------------------------------
s8="\nsamplecode\n"
print(s8.strip())
#----------------------------------------------------------------------
s9=" a b c d e f g "
print(s9.count(""))
print('''
      filepartition: /dev/sdal
      partition size: 450gb
      file system type: xfs
      ''')
print('''
      =================================
      sshd PID:1234
      ---------------------------------
      cround PID:5612
      ---------------------------------
      nfsd PID:7823
      --------------------------------
      atd PID:9078
      ===============================
      ''')
#------------------------------------------------------------------------------
b2="450"
b3="560"
sum=int(b2)+int(b3)
print(sum)
#------------------------------------------------------------------------
s15="14356.77"
float(s15)*0.12
#---------------------------------------------------------------------------
n=100; m=456.67
str(n)
str(m)
print(type(n),type(m))
m=str(m)
n=str(n)
print(type(n),type(m))
#---------------------------------------------------------------------------
a10=456
a9=int(a10)
a10=float(a10)
print(type(a9),type(a10))
#------------------------------------------------------------------------
s12="this is sample test"
s13="1.45"
s14=" "
print(len(s12))
print(len(s13))
print(len(s14))
print(len(s12)+len(s13)+len(s14))
#---------------------------------------------------------------------------
p1=input("enter a disk partition name:")
s17=int(input("enter {} partition size:".format(p1)))
p2=input("enter a disk partition name:")
s18=int(input("enter {} partition size:".format(p2)))
total=s17+s18
print("partition name: {}\t size:{}".format(p1,s17))
print("partition name: {}\t size:{}".format(p2,s18))
print("-----------------------------------------")
print("\t total partition size:{}".format(total))
print("---------------------------------------")
#------------------------------------------------------------------------------
n="root"
n2="Root"
print(n==n2)
counter=650
print(counter>1000)
lb=0.345
print(lb<0.045)
#---------------------------------------------------------------------------------
pno=int(input("enter a partition number:"))
print(pno >=1 and pno <=4)
#--------------------------------------------------------------------------------
dname=input("enter a disk name:")
print(dname=="scsi" or dname=="HDA")
#-----------------------------------------------------------------------------
print("x" in "root:x:bin")
print("bash" in "/usr/bin/bash:sh")
print("oracle" in "root:/usr/bin/sql")
print("-" in "userA-userB-userC")
#------------------------------------------------------------------------------------
enquiryno=int(input("enter number"))
if(enquiryno > 5000):
      print("true")
else:
      print("false")
#-----------------------------------------------------------------------------------
d=input("enter a database name:")
if(d=="oracle"):
      port=1234
else:
      port=5545
print("d:{}\t port number:{}".format(d,port))
#------------------------------------------------------------------------------------
s0="450-itemA:50$,city1~city2"
code=input("enter a specialchar:")
if(code in s0):
      print("found{}".format(code))
else:
      print("Not found{}".format(code))
#---------------------------------------------------------------------------------
f1=input("enter a filename:")
if(f1=="p1.py" or f1=="p2.java"):
      print("is matched{}".format(f1))
f2 = int(input("enter a filesize:"))
if(f2>100 and f2 <200):
      print("filesize {} is 101-199 range:".format(f2))
#-----------------------------------------------------------------------
var=input("enter a shell name:")
if(var=="bash"):
      fname="bashrc"
elif(var=="ksh"):
      fname="kshrc"
elif(var=="cshrc"):
      fname="psprofile"
else:
      print("sorry input shell :{} is not matched".format(var))
      print("initializing default shell and profiled filename")
      var="/bin/nologin"
      fname="/etc/profile"
print("shell name:{} \t profile filename:{}".format(var,fname))
#---------------------------------------------------------------------------------------------
eno=int(input("enter a business enquiry number:"))
if(eno>500 and eno<600):
      qno=int(input("enter a quotation number:"))
      if(qno >= 200 and qno <= 300):
            cname=input("enter a customer name:")
            if(cname=="klabs" or cname=="oracle" or cname=="apx"):
                  print("equiry no:{}\tQuotation no:{}\ncustmor:{}".format(eno,qno,cname))
            else:
                  print("sorry customer name is not-matched")
      else:
            print("invalid quotation number")
else:
      print("sorry enquiry number is invalid")
#-----------------------------------------------------------------
pin=1234
count=0
while(count<3):
      p=int(input("enter a pin:"))
      count=count+1
      if(p== pin):
            print("success pin is matched at {}time".format(count))
            break
if(pin != p):
      print("sorry pin is blocked")
#----------------------------------------------------------------
n="abcae5agpaoae"
c=0
for var in n:
    if(var == "x"):
        c=c+1
print(c)
#--------------------------------------------------------------
n1="a5bc9d3e2"
for var in n1:
    if(var == "5" or var == "9" or var=="3" or var=="2"):
        continue
    else:
        print(var)
#-----------------------------------------------------------------
g="123456789"
t=0
for var in g:
    t=t+int(var)
else:
    print("sum of {} value is {}".format(g,t))
#-----------------------------------------------------------------
g1="A2B3c4d5E"
for var in g1:
    if(var=="2" or var=="3" or var=="4" or var=="5"):
        print(var+"GB")
    else:
        if(var.isupper()):
            print(var.lower())
        else:
            print(var)
#---------------------------------------------------------------
terms=10
num1,num2=0,1
count=0
print("fibonacci sequence:")
while count< terms:
    print(num1,end=" ")
    temp=num1+num2
    num1=num2
    num2=temp
    count +=1
#---------------------------------------------------------------
num=1234
reverse_number=0
print("given number",num)
while num>0:
    reminder = num % 10
    reverse_number =(reverse_number*10)+reminder 
    num=num//10
print("revered number",reverse_number)
#----------------------------------------------------------------------
L=["/etc/passwd",1233,"4KB","root","directory","2021-02-20"]
print(L[0],L[2])
print(L[4],L[5])
print(L[-3:])
print(L[:2])
print(L[7])
#-------------------------------------------------------------------
Size=[100,200,300,400,500]
for var in Size:
    r=str(var)+"GB"
    print(r)
#--------------------------------------------------------------------
LB=[0.12,0.34,1.34,4.5,0.02]
t=0
for var in LB:
    t=t+var
else:
    print("sum of LoadBalance:{}".format(t))
#-----------------------------------------------------------------
LB=[0.12,0.34,1.34,4.5,0.02]
t=0
for var in LB:
    t=t+var
else:
    print("sum of LoadBalance:{}".format(t))
#-------------------------------------------------------------
fnames=["pl.log","p2.c","p3.c","p4.c","p5.c","test.java","test.html"]
if "p3.c" in fnames:
    print("yes file p3.c is exists")
else:
    print("sorry file p3.c is not exists")
#---------------------------------------------------------------
if "index.html" in fnames:
    print("yes file index.html is exists")
else:
    print("sorry file index.html is not exists")
#--------------------------------------------------------------
var=input("enter a filename:")
if(var in fnames):
    print("yes file {} is exists".format(var))
else:
    print("yes file {} is not exists".format(var))
#-----------------------------------------------------------------
hosts=[]
c=0
while(c<5):
    var=input("enter a hostname:")
    hosts.append(var)
    c=c+1
print("size:{}".format(len(hosts)))
#---------------------------------------------------------------------------
fnames=["p1.log","p2.c","p3.c","p4.c","p5.c","test.java","test.html"]
var=input("enter a filename:")
if var in fnames:
    print("file:{} is found at {} index.".format(var,fnames.index(var)))
else:
    print("sorry file:{} is not exists".format(var))
    fnames.append(var)
print("size of a list:{}".format(len(fnames)))
#----------------------------------------------------------------------------
fnames =("p1.log","p2.log","p3.c","p4.c","p5.c","p6.c","index.html")
count=0
for var in fnames:
    count=count+1
    print("{}. {}".format(count,var))
else:
    print("total no.of tuple elements:{}".format(count))
#------------------------------------------------------------------------------
dbs=("/user/bin/oracle","/usr/bin/sql","usr/bin/sqlite3")
t1=list(dbs)
t1.append("/usr/bin/mysql")
t1[0]="/usr/bin/oracle10"
print(t1)
del(t1[-2])
dbs=tuple(t1)
print(dbs)
#-------------------------------------------------------------------------------
fs=("ext4","ext3","xfs","btrfs","ntfs","fat16")
print(fs[-2:])
print(fs[:2])
print(fs[2:5])
var=input("enter a filename:")
if var in fs:
    print("yes inputa filesystem {} is exists".format(var))
else:
    print("sorry input filesystem {} is not exists".format(var))
#---------------------------------------------------------------------------------
server_details={}
k=input("enter an alias name:")
v=input("enter an ip address:")
server_details[k]=v
print(server_details[k])
server_details[k]="127.0.0.1"
print("updated_dict")
print(server_details[k])
#-----------------------------------------------------------------------------------
s1="unix-server"
s2="linux-server"
s3="10.10.20.30"
s4="10.20.20.45"
L=["winx-server","10.42.65.45"]
t=("aix-server","10.42.98.78")
d={}
print(d)
d[s1]=s3
d[s2]=s4
d[L[0]]=L[1]
d[t[0]]=t[1]
print(d)
#-------------------------------------------------------------------------------------
server_details={}
print("size of dict:{}".format(len(server_details)))
count=0
while(count<5):
    k=input("enter an alias name:")
    v=input("enter an ip address:")
    server_details[k]=v
    count+=1
print("size of dict:{}",format(len(server_details)))
for var in server_details:
    print(var,server_details[var])
#--------------------------------------------------------------------------------------
fs={}
fs.setdefault("k1","/dev/sda1")
fs.setdefault("k2","/dev/sda2")
print(fs)
print(fs.get("k1"))
#----------------------------------------------------------------------------------------
for v in range(15,5,-1):
    print(v)
db=["oracle","sql","plsql","sqlite3"]
for var in range(len(db)):
    print(db)
L=[]
r=0
for v in range(5):
    r=r+var
    L.append(r)
else:
    print("list of elements:{}".format(L))
    print("total no.of elements:{}".format(len(L)))
#-----------------------------------------------------------------------------------
n=7
for row in range(1,n):
    for column in range(1, row + 1):
        print("*", end=" ")
    print(" ")
#------------------------------------------------------------------------------------
def upload():
    fname=input("enter a filename:")
    fileindex=input("enter a file index number:")
    fileowner=input("enter a file owner name:")
    fperm=input("enter {} a file :".format(fname))
    download(fname,fileindex,fileowner,fperm)
    print("exit from upload block")
def download(a1,a2,a3,a4):
    print('''
          file name:{}
          file index: {}
          file owner:{}
          file permission:{}
          '''.format(a1,a2,a3,a4))
upload()
#-------------------------------------------------------------------------------------
f=lambda a1,a2,a3:a1+a2*a3
print(f(10,20,30))
f2=lambda a1,a2:a1>a2
print(f2(200,20))
f3=lambda a1,a2:a1.upper()+a2.lower()
print(f3("python","programming"))
#---------------------------------------------------------------------------------------
L=["python","java","linux","bashscript","oracle"]
print([v.title() for v in L])
cost=[1000,2000,3000,4000,5000]
print([v*0.12 for v in cost])
#-------------------------------------------------------------------------
d={"product1":1000,"product2":2050,"product":4500,"product4":5000}
updated=({k:v*12 for k,v in d.items()})
print(updated)
#------------------------------------------------------------------------------------------
print(list(map(lambda var:var.upper(),["kumar","tom","karthik","ediip"])))
#------------------------------------------------------------------------------------------
emp_cost=[1000,2000,3000,4000,5000,6000,8000,9000]
print(list(filter(lambda a1:a1>4000 and a1<7000 ,emp_cost)))
names=["karthik","visha","theeba","edipp","U.JOKIM","Iseq"]
def test_vowels(x):
    return x[0].lower() in "aeio"
filtered_names=filter(test_vowels,names)
print(list(filtered_names))
#------------------------------------------------------------------------------------------
from functools import reduce
L=["kumar,1000","arun,2000","vijay,3000","tom,4000","zion,5000"]
print(reduce(lambda a,b:int(a)+int(b),[var.split(",")[1] for var in L]))
chars=["1","k","3","r","0","5","s","u",":","m","4"]
print(reduce(lambda a,b:a+b,list(filter(lambda a: a in "krosum", chars))).upper()+"Labs")
#-----------------------------------------------------------------------------------------------------------
file = open("D:\\text1.txt", "r")
data = file.read()
print(data)
file.close()
#------------------------------------------------------------------------------------------------------
file = open("D:\\text1.txt", "w")
file.write("Hello Python\n")
file.write("Welcome to File Handling")
file.close()
print("File written successfully")
#-------------------------------------------------------------------------------------------------------------
# 1. Write a file
f = open("D:\\text1.txt", "w")
f.write("Hello Python\n")
f.write("Welcome to File Handling")
f.close()
# 2. Read a file
f = open("D:\\text1.txt", "r")
print("File Content:")
print(f.read())
f.close()
# 3. Append a file
f = open("D:\\text1.txt", "a")
f.write("\nPython Programming")
f.close()
# 4. Read updated file
f = open("D:\\text1.txt", "r")
print("\nUpdated Content:")
print(f.read())
f.close()