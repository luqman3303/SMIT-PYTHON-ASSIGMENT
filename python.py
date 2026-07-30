
# //.................... Simple Interest Calculator................//
print("Assignment By M Luqman ALi")
Amount=int(input("Enter Amount"))
Interest=float(input("Enter Interest"))
Time=int(input("Enter Time"))
total_interest=Amount * Interest + Amount
print(f"This the Total Amount = {total_interest} you have to pay at {Time} , your Interest Amount is {Amount * Interest}")

# //....................Even or Odd Checker................//
print("Assignment By M Luqman ALi")
num=int(input("Enter Number"))
if num%2 == 0:
    print("Its even")
elif num%2!= 0:
    print("Its Odd")
elif num < 0:
    print("It Neg Num")
else:
    print("Enter Correct Num")
#//.............Grade Calculator...........//
print("Assignment By M Luqman ALi")
Num=float(input("Enter number"))
if (Num >=90)  and (Num <=100):
    print("Its A Grade")
elif (Num >=75) and (Num <=80):
    print("Its B Grade")
elif (Num >=60) and (Num <=74):
     print("Its C Grade")
elif (Num >=40) and (Num <=59):
    print("Its D Grade")
else:
    print("You are Fail")

# //................... Table of a Number...............//
print("Assignment By M Luqman ALi")
T=int(input("Enter Num"))
for i in range(0,11):
    print(T, "*" , i , "=" , T*i)

# //...........Sum of Digits ................//
print("Assignment By M Luqman ALi")
import math
sod=math.factorial(int(input("enter number")))

print(sod) 

# //................Reverse a Number...............//
print("Assignment By M Luqman ALi")
num = int(input("enter number"))
reversed_num = int(str(num)[::-1])

print(reversed_num)  

# //...............Prime Number Checker................//
print("Assignment By M Luqman ALi")
pnum=int(input("enter number"))
if pnum % 2==1:
    print("its prime number")
elif pnum % 2==0:
    print("its not  prime number")
else:
    print("enter correct number")

# //.................Sum of Natural Numbers .............//
print("Assignment By M Luqman ALi")
ns = int(input("Enter a number: "))

# Sum using for loop

sum_for = 0

for i in range(1, ns + 1):
    sum_for += i

print("Sum using for loop:", sum_for)

# Sum using while loop

sum_while = 0
t = 1

while t <= ns:
    sum_while += t
    t += 1

print("Sum using while loop:", sum_while)

# //..................... Simple Calculator...........//
print("Assignment By M Luqman ALi")
print("THE CALCULATOR")
num1=int(input("Enter 1st num"))
operators=input("enter operator")
num2=int(input("Enter 2nd num"))
if operators == "+":
    print(f"This Is Sum of {num1} ,{num2} = {num1 + num2}")
elif operators =="-":
    print(f"This Is The Subtraction of {num1} ,{num2} = {num1 - num2}")
elif operators == "/":
    print(f"This Is The Division of {num1} ,{num2} = {num1 / num2}")
elif operators == "*":
    print(f"This Is The Multiplication of {num1} ,{num2} = {num1 * num2}")
elif operators == "//":
    print(f"This Is The Floor Division of {num1} ,{num2} = {num1 // num2}")
elif operators == "%":
    print(f"This Is The Modulus of {num1} ,{num2} = {num1 % num2}")
elif operators == "**":
    print(f"This Is The Exponentiation of {num1} ,{num2} = {num1 ** num2}")
else:
    print("Enter Correct Num")
    
# //............Star..............//
print("Assignment By M Luqman ALi")
star = int(input("Enter a number: "))

for i in range(1, star + 1):
    for j in range(i):
        print("*", end=" ")
    
    print()
    