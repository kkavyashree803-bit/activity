#a2-1-------------------------------------------------------------------------------------
import os
import time
for i in range(5):
    os.system("uptime")
    time.sleep(2)
#a2-2-------------------------------------------------------------------------------------
numbers = [16, 50, 300, 5, 40, 110]
total = sum(numbers)
print("Sum =", total)
#a2-3 ------------------------------------------------------------------------------------
hosts = ['host01', 'host02', 'host03', 'host04', 'host05']
for host in hosts:
    print(host)
if 'host03' in hosts:
    print("host03 exists")
else:
    print("host03 does not exist")  
#a2-4--------------------------------------------------------------------------------------
import os
files = []
for i in range(5):
    name = input("Enter file name: ")
    files.append(name)
print("List of files:")
print(files)
for name in files:
    os.system("ls -l " + name)
#a2-5--------------------------------------------------------------------------------------
os_names = ["Windows", "Linux", "Mac", "Unix", "Android"]
print(os_names[0])
print(os_names[1])
os_names[1] = "Ubuntu"
print("Modified value:", os_names[1])
print("All list details:")
print(os_names)
#a2-6------------------------------------------------------------------------------------
servers = ("server1", "server2", "server3", "server4", "server5")
print(servers[0])
print(servers[1])
servers[1] = "server6"
print(servers)
#a2-7----------------------------------------------------------------------------------
emp = [
    "ram,sales,pune,1000",
    "kumar,prod,chennai,2000",
    "arun,sales,pune,3000",
    "xerox,HR,mumbai,4500"
]
total = 0
for data in emp:
    details = data.split(",")
    print("Employee:", details[0])
    print("Working place:", details[2])
    total += int(details[3])
print("Total salary:", total)
#a2-8----------------------------------------------------------------------------------------------
Conf_files = ("/etc/passwd", "/etc/pam.d", "/etc/hosts")
print("Total files:", len(Conf_files))
print("First file:", Conf_files[0])
print("Last file:", Conf_files[-1])
Conf_files = Conf_files + ("/etc/sysconfig", "/etc/hostname")
for file in Conf_files:
    print(file)
#a2-9-------------------------------------------------------------------------------------------
data = "root:bin:x:bash,userA:usr:bin:ksh,userB:usr:bin:sh"
values = data.split(",")
for value in values:
    print(value)
#a2-10----------------------------------------------------------------------------
L1 = ["Line1\n", "Line2\n", "Line3\n", "Line4\n",
      "Line5\n", "Line6\n", "Line7\n", "Line8\n"]
# a. First 5 lines
print(L1[:5])
# b. Insert at 2nd index
L1.insert(2, "LineXYZ\n")
# c. Last 5 elements
print(L1[-5:])
# d. Convert list into tuple
T1 = tuple(L1)
print(type(T1))
#a2-11------------------------------------------------------------------------------
users = []
for i in range(5):
    name = input("Enter employee name: ")
    users.append(name)
users.sort()
print("Employee names in sorted order:")
print(users)
#a2-12
Files = ("p1.log", "p2.log", "p3.log", "p4.log", "p5.log")
for i, file in enumerate(Files, start=1):
    print(i, ".", file)
print("Total No. of log files are:", len(Files))
#a2-13-------------------------------------------------------------------------------------------------
#a Index 10 is beyond the list length, so slicing returns an empty list.
#b continue skips the current iteration when the value is wed.
#c Test2.log exists in the tuple.
#d split("/") separates the string using /. The last element is text
#e mon occurs 3 times.
#f reverse=True sorts the list in descending order.
#a2-14------------------------------------------------------------------------------------------------------------
#a Tuple does not support append()
#b IndexError: list index out of range
#c append() accepts only one argument.
#d Strings are immutable.
#e notin is invalid syntax.
#f Cannot add integer and string directly.
#file handling--------------------------------------------------------------------------------
total = 0
with open("emp.csv", "r") as file:
    for line in file:
        data = line.strip().split(",")

        name = data[0]
        salary = int(data[2])

        print("Employee:", name)
        print("Salary:", salary)

        total += salary

print("Total salary:", total)
#2---------------------------------------------------------------------------------
import os
filename = input("Enter file name: ")
if os.path.exists(filename):
    with open(filename, "r") as file:
        count = len(file.readlines())

    print("Total number of lines:", count)
else:
    print("File does not exist")
#3------------------------------------------------------------------------
old = input("Enter source file: ")
new = input("Enter destination file: ")
with open(old, "r") as file:
    data = file.read()
with open(new, "w") as file:
    file.write(data)
print("File copied successfully")
#4
ignore = ["tcsh", "p1sh", "csh"]
with open("Process.log", "r") as file:
    for line in file:
        shell = line.strip()

        if shell not in ignore:
            print(shell)