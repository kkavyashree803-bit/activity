#1
import string
sentence=input("enter a sentence:").lower()
for p in string.punctuation:
    sentence=sentence.replace(p,"")
word = sentence.split()
freq={}
for word in word:
    freq[word]=freq.get(word,0)+1
print("word frequency:",freq)
print("most frequency:",max(freq,key=freq.get))
#-----------------------------------------------------------------------------------------------------------------
#2
a=[10,20,30,20,40,50]
b=[30,40,60,70,30]
x=set(a)
y=set(b)
common=sorted(x & y)
unique=sorted(x ^ y)
merged=tuple(sorted(x|y))
print("common:",common)
print("unique:",unique)
print("merged:",merged)
#------------------------------------------------------------------------------------------------------------
#3
units=int(input("enter units:"))
if units<0:
    print("invalid units")
else:
    if units <= 100:
        energy=units*2
    elif units <=200:
        energy=200+(units-100)*3
    elif units <= 300:
        energy = 500+(units - 200)*5
    else:
        energy=1000+(units-300)*7
    service=100
    subtotal=energy+service
    surcharge=subtotal*0.10 if subtotal>1000 else 0 
    total =subtotal+surcharge
    print("energy:",energy)
    print("service:",service)
    print("surcharge:",surcharge)
    print("total:",total)
#--------------------------------------------------------------------------------------------------
#4
start=int(input("enter start:"))
end=int(input("enter end:"))
primes=[]
for n in range(start,end+1):
    if n>1:
        for i in range(2,n):
            if n%i==0:
                break
        else:
            primes.append(n)
print("primes:",primes)
print("count:",len(primes))
print("sum:",sum(primes))
if primes:
    print("average:",round(sum(primes)/len(primes),2))
else:
    print("no prime numbers")
#-------------------------------------------------------------------------------------------------
#5
students={
    "arun":[85,78,92],
    "priya":[95,88,91],
    "rahul":[45,55,60],
    "divya":[70,82,75]
}
topper=""
highest=0
for name,marks in students.items():
    total =sum(marks)
    avg=total/len(marks)
    if avg>=90:
        grade="A+"
    elif avg>=80:
        grade="A"
    elif avg>=70:
        grade="B"
    elif avg>=60:
        grade="C"
    elif avg>=50:
        grade="D"
    else:
        grade="F"
    print(name,total,round(avg,2),grade)
    if total > highest:
        highest=total
        topper=name
print("class Topper:",topper)
#--------------------------------------------------------------------------------------------------------------------
#6
balance=5000
history=[]
while True:
    print("\n1. check balance")
    print("2. deposit")
    print("3. withdraw")
    print("4. transaction history")
    print("5. exit")
    choice=int(input("enter choice:"))
    if choice==1:
        print("balance:",balance)
    elif choice==2:
        amount=int(input("enter amount:"))
        if amount>0:
            balance += amount
            history.append("deposited:" + str(amount))
            print("deposit successful")
        else:
            print("invalid amount")
    elif choice==3:
        amount=int(input("enter amount:"))
        if amount<=0:
            print("invalid amount")
        elif amount > balance:
            print("insufficient balance")
        else:
            balance -= amount
            history.append("withdraw:"+str(amount))
            print("withdrawal successful")
    elif choice ==4:
        print(history)
    elif choice ==5:
        print("Thank you!")
        break
    else:
        print("invalid choice")
#----------------------------------------------------------------------------------------------------------
#7
def calculate_salary(name,basic,hra=20,da=10):
    HRA=basic*hra/100
    DA=basic*da/100
    gross=basic+HRA+DA
    tax=gross*5/100
    net=gross-tax
    return{
        "Name":name,
        "Basic":basic,
        "HRA":HRA,
        "DA":DA,
        "Gross":gross,
        "Tax":tax,
        "Net Salary":net
    }
result=calculate_salary("ravi",30000)
print(result)
#----------------------------------------------------------------------------------------------------------
#8

import re
from collections import Counter

try:
    with open("D:\\text1.txt", "w") as f:
        f.write("python is a programming language.\n")
        f.write("python is easy to learn.\n")
        f.write("python supports files handling.\n")

    with open("D:\\text1.txt", "r") as f:
        text = f.read()

    lines = text.splitlines()
    words = re.findall(r"\b\w+\b", text.lower())
    freq = Counter(words)

    print("Lines:", len(lines))
    print("Words:", len(words))
    print("Characters:", len(text))
    print("Longest word:", max(words, key=len))
    print("Most frequent:", freq.most_common(1)[0][0])

except FileNotFoundError:
    print("File not found")
#-------------------------------------------------------------------------------------------------------
#9
import csv
import os
file = "D:\\text1.txt"
if not os.path.exists(file):
    with open(file, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["RollNo", "Name", "Marks"])
while True:
    print("\n1.Add")
    print("2.Display")
    print("3.Search")
    print("4.Update")
    print("5.Delete")
    print("6.Exit")
    ch = int(input("Enter choice: "))
    with open(file, "r") as f:
        data = list(csv.reader(f))
    if ch == 1:
        r = input("Roll No: ")
        if any(row[0] == r for row in data[1:]):
            print("Duplicate Roll No")
        else:
            n = input("Name: ")
            m = input("Marks: ")
            data.append([r, n, m])
    elif ch == 2:
        for row in data:
            print(row)
    elif ch == 3:
        r = input("Enter Roll No: ")
        for row in data[1:]:
            if row[0] == r:
                print(row)
    elif ch == 4:
        r = input("Enter Roll No: ")
        for row in data[1:]:
            if row[0] == r:
                row[2] = input("New Marks: ")
    elif ch == 5:
        r = input("Enter Roll No: ")
        data = [data[0]] + [row for row in data[1:] if row[0] != r]
    elif ch == 6:
        break
    else:
        print("Wrong choice")
        continue
    with open(file, "w", newline="") as f:
        w = csv.writer(f)
        w.writerows(data)
    print("Operation completed")
#-------------------------------------------------------------------------------------------------------
#10
import sqlite3
con = sqlite3.connect("company1.db")
cur = con.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS employees(emp_id INTEGER PRIMARY KEY,name TEXT NOT NULL,department TEXT NOT NULL,salary REAL NOT NULL)""")
con.commit()
while True:
    print("\n1. Insert")
    print("2. Display")
    print("3. Search")
    print("4. Update salary")
    print("5. Delete")
    print("6. Filter Salary")
    print("7. Department Average")
    print("8. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        try:
            i = int(input("ID: "))
            n = input("Name: ")
            d = input("Department: ")
            s = float(input("Salary: "))
            cur.execute("INSERT INTO employees VALUES(?,?,?,?)",(i, n, d, s))
            con.commit()
            print("Inserted successfully")
        except sqlite3.IntegrityError:
            print("Duplicate ID")

    elif ch == 2:
        cur.execute("SELECT * FROM employees")
        print(cur.fetchall())
    elif ch == 3:
        i = int(input("Enter ID: "))
        cur.execute("SELECT * FROM employees WHERE emp_id=?",(i,) )
        print(cur.fetchall())
    elif ch == 4:
        i = int(input("Enter ID: "))
        s = float(input("New salary: "))
        cur.execute("UPDATE employees SET salary=? WHERE emp_id=?",(s, i))
        con.commit()
        print("Updated successfully")
    elif ch == 5:
        i = int(input("Enter ID: "))
        cur.execute("DELETE FROM employees WHERE emp_id=?",(i,) )
        con.commit()
        print("Deleted successfully")
    elif ch == 6:
        s = float(input("Enter salary: "))
        cur.execute("SELECT * FROM employees WHERE salary>?",(s,) )
        print(cur.fetchall())
    elif ch == 7:
        cur.execute("""SELECT department, AVG(salary)FROM employeesGROUP BY department""")
        print(cur.fetchall())
    elif ch == 8:
        print("Exiting program...")
        break
    else:
        print("Wrong choice")
con.close()
#----------------------------------------------------------------------------------------------------------------------