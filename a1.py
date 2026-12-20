#a1-2---------------------------------------------------------------------------------------------
w="welcome to python"
print(w)
#a1-3-----------------------------------------------------------------------------------------
print("My name is:Kavyashree k\t From Bangalore")
#a1-4---------------------------------------------------------------------------------------------
# This is single line comment
print ("this single line comment")
#multiline comment
print("hello")
'''
This is multiline comments
this is sample text code
this codes are documented
'''
print("this multi-line comment")
#a1-5--------------------------------------------------------------------------------------------
print(help(str))
#a1-6------------------------------------------------------------------------------------------
var="kavyashree k"
print("Hello...",var)
#a1-7------------------------------------------------------------------------------------------
fname="kavya"
iname="shree"
name=fname+iname
print(len(name))
#a1-8------------------------------------------------------------------------------------------
no=56
item_cost=509.56
description=""
print(type(no))
print(type(item_cost))
print(type(description))
#a1-9----------------------------------------------------------------------------------------------------
os=""
os="linux"
print("x" in os)
#a1-10-------------------------------------------------------------------------------------------------
name=input("enter a studentname:")
s1=int(input("enter a subject1:"))
s2=int(input("enter a subject2:"))
s3=int(input("enter a subject3:"))
total=s1+s2+s3
avg=total/3
print(name,s1,s2,s3,total,avg)
#a1-11--------------------------------------------------------------------------------------------------
eno=int(input("Enter a business enquiry number :"))
if(eno >=500 and eno<=600):
    qno=int(input("Enter a quotation number:"))
    if(qno>=550 and qno<=650):
        cname=input("Enter a customer name:")
        if(cname == "IBM" or cname == "ORACLE" or cname == "HP" or cname == "KLABS"):
            po=int(input("Enter a po number:"))
            if(po>=500 and po<=1000):
                print("Enquiry number:%d\tQuotation number:%d\n"%(eno,qno))
                print("Customer name:%s\tPO Number:%d"%(cname,po))
            else:
                print("Invalid po number")
        else:
            print("Invalid customer name")
    else:
        print("Invalid quotation number")
else:
    print("Invalid enquiry number")
#a1-12--------------------------------------------------------------------------------------------------
import os

print("************* System Info ***************")
print("1. Kernel details")
print("2. CPU Load balance")
print("3. Login and hostname details")
print("4. Mounted File system")
print("5. EXIT")

choice = int(input("Enter your choice: "))

if choice == 1:
    os.system("uname -r")

elif choice == 2:
    os.system("uptime")

elif choice == 3:
    os.system("whoami && hostname")

elif choice == 4:
    os.system("df -h")

elif choice == 5:
    print("Exit")

else:
    print("Invalid choice")
#a1-13----------------------------------------------------------------------------------------------------
import os
import time

for i in range(5):
    os.system("uptime")
    time.sleep(2)
#a1-14
pin=1234
count=0
max=3
while(count<max):
    PIN=int(input("Enter a pin number:"))
    count=count+1
    if(pin==PIN):
        break
if(pin != PIN):
    print("Sorry your pin is blocked")
else:
    print("Success input PIN is matched at %d time"%(count))
#a1-15
s1="bin:usr:daemon:/bin/bash:x:/usr/bin/tcsh:false"
c=s1.count(":")
print(c)
s2="This is sample test line\n"
print(s2.strip())
