# Q1  Positive, negative or zero
number = float(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# Q2  Even or odd
number =int(input("Enter an integer: "))

if number % 2== 0:
    print("Even")
else:
    print("Odd")


# Q3: Largest of three (without max)
a =float(input("Enter first number: "))
b =float(input("Enter second number: "))
c =float(input("Enter third number: "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print(f"Largest: {largest:g}")


# Q4 Grade  calculator
marks =int(input("Enter marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("A+")
elif marks >= 80:
    print("A")
elif marks >= 70:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 50:
    print("D")
else:
    print("Fail")


# Q5:  Leap year
year =int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year")


# Q6  Login system
username ="admin"
password ="1234"

entered_username= input("Enter username: ")
entered_password= input("Enter password: ")

if entered_username != username:
    print("User not found")
elif entered_password != password:
    print("Wrong password")
else:
    print("Login successful")


# Q7   Electricity bill
units= int(input("Enter units consumed: "))

if units < 0:
    print("Invalid units")
elif units <= 100:
    bill = units * 10
    print(f"Total bill: Rs. {bill}")
elif units <= 200:
    bill = 100 * 10 + (units - 100) * 15
    print(f"Total bill: Rs. {bill}")
else:
    bill = 100 * 10 + 100 * 15 + (units - 200) * 20
    print(f"Total bill: Rs. {bill}")


# Q8  Triangle type
a =float(input("Enter side 1: "))
b= float(input("Enter side 2: "))
c =float(input("Enter side 3: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Invalid triangle")
elif a + b <= c or a + c <= b or b + c <= a:
    print("Invalid triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or a == c or b == c:
    print("Isosceles")
else:
    print("Scalene")


# Q9  Simple calculator
a= float(input("Enter first number: "))
b = float(input("Enter second number: "))
operator= input("Enter operator (+, -, *, /, %): ").strip()

if operator == "+":
    print(f"Result: {a + b:g}")
elif operator == "-":
    print(f"Result: {a - b:g}")
elif operator == "*":
    print(f"Result: {a * b:g}")
elif operator == "/" or operator == "%":
    if b == 0:
        print("Error: cannot divide by zero")
    elif operator == "/":
        print(f"Result: {a / b:g}")
    else:
        print(f"Result: {a % b:g}")
else:
    print("Invalid operator")