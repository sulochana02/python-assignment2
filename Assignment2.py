# Bitwise operator
#1.
a=10
b=6
print(a & b)
#2.
x=12
y=5
print(x|y)
#3.
num =8
print(~num)
#4.
a=15
b=9
print(a^b)
#5.
num=7
print(num<<2)
#6.
num=20
print(num>>1)
#7.AND RESULT
a=int(input("Enter First AND number: "))
b=int(input("Entersecond number: "))
print(a & b)
#8.XOR RESULT
x=int(input("Enter First XOR number: "))
y=int(input("Entersecond number: "))
print(x^y)
#String task
#9.
text="hi"
print(text*4)
#10.
text1="python"
print(text1*3)
#11.
a="super"
b="man"
result=a+b
print(result)
#12.
one="hello"
two=" "
three="world"
print(one+two+three)
#13.
name=input("enter your name: ")
print(name*5)
#14.
str1=input("enter first string:")
str2=input("enter second number:")
result=str1+str2
print(result)

#input & type casting task
#15.
name=input("enter your name: ")
print(type(name))

#16.
age = int(input("Enter your age: "))
print("Your age is:", age)
#17.
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
sum = num1 + num2
print("The sum is:", sum)
#18.
mark1 = float(input("Enter first mark: "))
mark2 = float(input("Enter second mark: "))

average = (mark1 + mark2) / 2
print("Average:", average)
#19.
a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

result = 3 * a * 2 + b - 2

print("Result:", result)
#20.
user= input("Enter a number: ")

print("Before type casting:")
print("Value:", user)
print("Data type:", type(user))

# Type casting to integer
user = int(user)

print("\nAfter type casting:")
print("Value:", user)
print("Data type:", type(user))

#Unit digit task
#21.
num = input("Enter a number: ")

last_digit = num[-1]

print("Last digit:", last_digit)
#22.
num = int(input("Enter a number: "))

unit_digit = num % 10

print("Unit digit:", unit_digit)
#23.
num = input("Enter a number: ")

last_digit = num[-1]

print("Last digit:", last_digit)
#24.
num = int(input("Enter a number: "))

second_last_digit = (num // 10) % 10

print("Second last digit:", second_last_digit)
#25.
num = int(input("Enter a 5-digit number: "))

last_digit = num % 10

print("Last digit:", last_digit)
#IF statement task
#26.
if 10 >= 5:
    print("10 is greater than or equal to 5")
#27.
num = int(input("Enter a number: "))

if num > 50:
    print("The number is greater than 50")
else:
    print("The number is not greater than 50")  
#28.
age = int(input("Enter your age: "))

if age >= 18:
    print("Age is greater than or equal to 18")
else:
    print("Age is less than 18")
#29.
num = int(input("Enter a number: "))

if num > 100:
    print("The number is greater than 100")
else:
    print("The number is not greater than 100")
 #30.
a= float(input("Enter a number: "))
if a >= 0:
    print("The number is greater than or equal to 0")
else:
    print("The number is less than 0")  
 #IF ELSE TASK
 # 31.
    num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is even")
else:
    print("The number is odd") 
 #32.
marks = float(input("Enter your marks: "))
if marks >= 35:
    print("Pass")
else:
    print("Fail")  
 #33.
num = float(input("Enter a number: "))
if num > 0:
    print("The number is positive")
elif num < 0:
    print("The number is negative")
else:
    print("The number is zero")   
 #34.
num = float(input("Enter a number: "))
if num > 10:
    print("The number is greater than 10")
else:
    print("The number is not greater than 10")   
#nested IF task
# 35.
age = int(input("Enter your age: "))
height = float(input("Enter your height in cm: "))
weight = float(input("Enter your weight in kg: "))

if age >= 18 and height >= 160 and weight >= 60:
    print("Selected")
else:
    print("Rejected")   
 #36.
marks = float(input("Enter your marks: "))
age = int(input("Enter your age: "))

if marks >= 60 and age >= 17:
    print("Eligible for admission")
else:
    print("Not eligible for admission")
 #37.
age = int(input("Enter your age: "))
height = float(input("Enter your height in cm: "))
weight = float(input("Enter your weight in kg: "))

if age >= 16 and height >= 150 and weight >= 50:
    print("Selected for sports")
else:
    print("Not selected for sports")
#Match statement Task
   #38.
day_number = int(input("Enter a number (1-7): "))

match day_number:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid input! Please enter a number between 1 and 7")
  #39.
num = int(input("Enter a number (1-3): "))
match num:
    case 1:
        print("Red")
    case 2:
        print("Blue")
    case 3:
        print("Green")
    case _:
        print("Invalid input! Please enter a number between 1 and 3")   
 #40.
num = int(input("Enter a number (1-4): "))

match num:
    case 1:
        print("Apple")
    case 2:
        print("Mango")
    case 3:
        print("Orange")
    case 4:
        print("Banana")
    case _:
        print("Invalid input! Please enter a number between 1 and 4")          
       
