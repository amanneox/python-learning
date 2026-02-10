# ============================================
# LESSON 4: Functions (Reusable Code Blocks)
# ============================================
# Run this file: python 04_functions.py

# --- LEARN ---

# A function is a reusable block of code that does a specific task

# Defining a simple function
def say_hello():
    print("Hello, World!")

# Calling the function
say_hello()
say_hello()  # you can call it as many times as you want

# Function with parameters (inputs)
def greet(name):
    print(f"Hello, {name}!")

greet("Aman")
greet("Python")

# Function with multiple parameters
def add(a, b):
    result = a + b
    print(f"{a} + {b} = {result}")

add(5, 3)
add(10, 20)

# Return values - function gives back a result
def multiply(a, b):
    return a * b

answer = multiply(4, 5)
print(f"4 x 5 = {answer}")

# You can use returned values in expressions
total = multiply(3, 4) + multiply(2, 5)
print(f"Total: {total}")

# Default parameter values
def power(base, exponent=2):
    return base ** exponent

print(power(5))       # 25 (uses default exponent=2)
print(power(5, 3))    # 125 (exponent=3)

# Returning multiple values
def get_min_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = get_min_max([4, 1, 7, 3, 9])
print(f"Min: {lowest}, Max: {highest}")

# Functions can call other functions
def is_even(n):
    return n % 2 == 0

def describe_number(n):
    if is_even(n):
        print(f"{n} is even")
    else:
        print(f"{n} is odd")

describe_number(7)
describe_number(10)

# Variable scope - variables inside functions are LOCAL
def my_function():
    secret = "hidden"  # this only exists inside this function
    print(secret)

my_function()
# print(secret)  # This would cause an ERROR!

def celsius_to_fahrenheit(celsius):
    return celsius * 9/5 + 32

def is_palindrome(text):
    if text == text[::-1]:
        return True
    else:
        return False
    
def factorial(n):
    if(n==0):
        return 1
    return n * factorial(n-1)

def count_vowel(text):
    count = 0
    vow = ['a' , 'e' , 'i', 'o' , 'u']
    for char in text:
        if char in vow:
            count +=1
    return count
# ============================================
# EXERCISES
# ============================================

# Exercise 1: Write a function called `celsius_to_fahrenheit(celsius)`
# that converts Celsius to Fahrenheit and returns the result.
# Formula: F = C * 9/5 + 32
# Test it: celsius_to_fahrenheit(0) should return 32
#          celsius_to_fahrenheit(100) should return 212
# YOUR CODE HERE:


# Exercise 2: Write a function called `is_palindrome(text)` that returns
# True if the text reads the same forwards and backwards.
# Hint: text[::-1] reverses a string
# Test: is_palindrome("racecar") -> True
#       is_palindrome("hello") -> False
# YOUR CODE HERE:


# Exercise 3: Write a function called `factorial(n)` that calculates
# n! (n factorial). Example: 5! = 5 * 4 * 3 * 2 * 1 = 120
# Use a loop inside the function.
# YOUR CODE HERE:


# Exercise 4: Write a function called `count_vowels(text)` that returns
# how many vowels (a, e, i, o, u) are in the text.
# Test: count_vowels("hello world") -> 3
# YOUR CODE HERE:


# Exercise 5: Write a function called `create_receipt(items, prices)`
# that takes a list of item names and a list of prices,
# and prints a nice receipt like:
#   --- RECEIPT ---
#   Pizza       $12.99
#   Soda        $2.50
#   Fries       $4.99
#   ---------------
#   TOTAL:      $20.48
# Hint: Use zip(items, prices) to loop through both lists together
# YOUR CODE HERE:
