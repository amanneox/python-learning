# ============================================
# LESSON 2: If, Elif, Else (Making Decisions)
# ============================================
# Run this file: python 02_if_else.py

# --- LEARN ---

# Basic if statement
age = 20

if age >= 18:
    print("You are an adult")

# if/else
temperature = 35

if temperature > 30:
    print("It's hot outside!")
else:
    print("It's not too hot")

# if/elif/else (multiple conditions)
score = 75

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")

# Comparison operators
# ==  equals
# !=  not equals
# >   greater than
# <   less than
# >=  greater than or equal
# <=  less than or equal

# Logical operators: and, or, not
age = 20
has_id = True

if age >= 18 and has_id:
    print("You can enter")

if age < 13 or age > 65:
    print("You get a discount")

if not is_raining:
    print("No umbrella needed")

# Nested if
is_raining = True
has_umbrella = False

if is_raining:
    if has_umbrella:
        print("You're safe!")
    else:
        print("You'll get wet!")
else:
    print("Nice weather!")

# Checking strings
name = "Aman"
if name == "Aman":
    print("Welcome back, Aman!")

# in keyword - check if something is inside something else
fruits = ["apple", "banana", "mango"]
if "banana" in fruits:
    print("We have bananas!")

if "z" in "pizza":
    print("pizza has the letter z")


num = input("Enter a number: ")
if int(num) == 0:
    print("You entered zero")
elif int(num) > 0:
    print("You entered a positive number")
else:
    print("You entered a negative number")

password = input("Enter the password: ")
if password == "python123":
    print("Access granted")
else:
    print("Access denied")

year = int(input("Enter a year: "))
if(year % 4 == 0 and (year % 100 !=0 or year % 400 ==0)):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

(x , y , z) = float(input("Enter first number: ")), float(input("Enter second number: ")), float(input("Enter third number: "))
if x >= y and x >= z:
    largest = x
elif y >= x and y >= z:
    largest = y
else:
    largest = z 
print(f"The largest number is: {largest}")    


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    result = num1 + num2
    print(f"Result: {result}")
elif operator == "-":
    result = num1 - num2
    print(f"Result: {result}")
elif operator == "*":
    result = num1 * num2
    print(f"Result: {result}")  
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"Result: {result}")
    else:
        print("Error: Division by zero is not allowed.")


# ============================================
# EXERCISES
# ============================================

# Exercise 1: Ask the user for a number.
# Print whether it is positive, negative, or zero.
# YOUR CODE HERE:


# Exercise 2: Ask the user for a password.
# If it equals "python123", print "Access granted"
# Otherwise print "Access denied"
# YOUR CODE HERE:


# Exercise 3: Write a program that asks for a year
# and tells if it's a leap year.
# Rules: divisible by 4 AND (not divisible by 100 OR divisible by 400)
# Hint: use % (modulo) - it gives the remainder: 10 % 3 = 1
# YOUR CODE HERE:


# Exercise 4: Ask the user for 3 numbers.
# Print the largest one.
# Try doing it with if/elif/else (not using max())
# YOUR CODE HERE:


# Exercise 5: Simple calculator
# Ask for two numbers and an operator (+, -, *, /)
# Print the result
# Handle division by zero!
# YOUR CODE HERE:
