# ============================================
# LESSON 9: Modules and Packages
# ============================================
# Run this file: python 09_modules_and_packages.py

# --- LEARN ---

# A MODULE is just a .py file with code you can reuse.
# A PACKAGE is a folder of modules.
# Python has TONS of built-in modules ready to use!


# ---- IMPORTING MODULES ----

# Method 1: Import the whole module
import math

print(math.pi)          # 3.141592653589793
print(math.sqrt(16))    # 4.0
print(math.floor(3.7))  # 3
print(math.ceil(3.2))   # 4

# Method 2: Import specific things
from random import randint, choice

print(randint(1, 10))           # random number 1-10
colors = ["red", "blue", "green"]
print(choice(colors))           # picks a random item

# Method 3: Import with an alias (nickname)
import datetime as dt

today = dt.date.today()
print(f"Today is: {today}")

# Method 4: Import everything (NOT recommended - clutters namespace)
# from math import *


# ---- USEFUL BUILT-IN MODULES ----

# --- math: Mathematical functions ---
import math

print(f"Pi: {math.pi}")
print(f"Square root of 144: {math.sqrt(144)}")
print(f"Power: 2^10 = {math.pow(2, 10)}")
print(f"Absolute: {math.fabs(-42)}")

# --- random: Random numbers ---
import random

print(f"\nRandom int (1-100): {random.randint(1, 100)}")
print(f"Random float (0-1): {random.random():.4f}")

items = ["pizza", "burger", "sushi", "tacos"]
print(f"Random choice: {random.choice(items)}")

random.shuffle(items)  # shuffles in place
print(f"Shuffled: {items}")

# --- datetime: Dates and times ---
from datetime import datetime, date, timedelta

now = datetime.now()
print(f"\nCurrent date & time: {now}")
print(f"Year: {now.year}, Month: {now.month}, Day: {now.day}")
print(f"Formatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")

# Date arithmetic
tomorrow = date.today() + timedelta(days=1)
next_week = date.today() + timedelta(weeks=1)
print(f"Tomorrow: {tomorrow}")
print(f"Next week: {next_week}")

# --- os: Operating system interaction ---
import os

print(f"\nCurrent directory: {os.getcwd()}")
print(f"Files here: {os.listdir('.')[:5]}")  # first 5 files
print(f"Your username: {os.getlogin()}")

# Check if file/folder exists
print(f"Does 'example.txt' exist? {os.path.exists('example.txt')}")

# --- string: String utilities ---
import string

print(f"\nAlphabet: {string.ascii_lowercase}")
print(f"Digits: {string.digits}")
print(f"Punctuation: {string.punctuation}")

# --- json: Working with JSON data ---
import json

# Python dict to JSON string
person = {"name": "Aman", "age": 20, "hobbies": ["coding", "gaming"]}
json_string = json.dumps(person, indent=2)
print(f"\nJSON string:\n{json_string}")

# JSON string back to Python dict
data = json.loads(json_string)
print(f"Name from JSON: {data['name']}")

# --- collections: Special data structures ---
from collections import Counter

words = "the cat sat on the mat the cat smiled".split()
word_count = Counter(words)
print(f"\nWord counts: {word_count}")
print(f"Most common: {word_count.most_common(2)}")


# ---- CREATING YOUR OWN MODULE ----
# Any .py file is a module! If you have a file called "helpers.py"
# with functions in it, you can import them:
#
# helpers.py:
#   def greet(name):
#       return f"Hello, {name}!"
#
# main.py:
#   from helpers import greet
#   print(greet("Aman"))



# ---- INSTALLING EXTERNAL PACKAGES WITH PIP ----
# pip is Python's package manager. Run these in your terminal (not here):
#
# pip install requests      # for making HTTP requests
# pip install colorama       # for colored terminal text
# pip install flask          # for building web apps
# pip install pandas         # for data analysis
# pip install matplotlib     # for charts and graphs
#
# Then import them like any module:
# import requests
# import pandas as pd

# To see what's installed:
# pip list
#
# To uninstall:
# pip uninstall package_name
#
# To save your project's dependencies:
# pip freeze > requirements.txt
#
# To install from requirements file:
# pip install -r requirements.txt


# ============================================
# EXERCISES
# ============================================

# Exercise 1: Random password generator
# Use the `random` and `string` modules to generate a random password.
# The password should be 12 characters long and include:
# - uppercase letters, lowercase letters, digits, and symbols
# Print 3 different passwords.
# YOUR CODE HERE:
import random 
import string
def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print(generate_password())
print(generate_password(16))
print(generate_password(8))

# Exercise 2: Use the `datetime` module to:
# a) Print today's date in the format "February 06, 2026"
# b) Calculate how many days until your next birthday
# c) Print what day of the week you were born on
# Hint: .strftime("%A") gives the day name, .strftime("%B %d, %Y") for full date
# YOUR CODE HERE:
import datetime
print(datetime.datetime.now().strftime("%B %d, %Y"))
birthday = datetime.datetime(1998, 12, 31)
today = datetime.datetime.now()
print(f"Days until next birthday: {(birthday - today).days % 365}")
print(f"You were born on a {birthday.strftime('%A')}")


# Exercise 3: Use the `math` module to:
# a) Calculate the area of a circle with radius 7 (area = pi * r^2)
# b) Calculate the hypotenuse of a right triangle with sides 3 and 4
#    Hint: math.hypot(3, 4) or use the Pythagorean theorem with math.sqrt
# YOUR CODE HERE:
import math
radius = 7
area = math.pi * math.pow(radius, 2)
print(f"Area of circle with radius {radius}: {area:.2f}")
side1 = 3
side2 = 4   
hypotenuse = math.hypot(side1, side2)
print(f"Hypotenuse of right triangle with sides {side1} and {side2}: {hypotenuse}")

# Exercise 4: Create your own module!
# a) Create a file called "my_utils.py" with these functions:
#    - celsius_to_fahrenheit(c)
#    - fahrenheit_to_celsius(f)
#    - is_even(n)
#    - reverse_string(s)
# b) In this file, import and use your functions
# YOUR CODE HERE:


# Exercise 5: Use the `os` module to:
# a) List all .py files in the current directory
# b) Get the size of each .py file
# c) Print them sorted by size (largest first)
# Hint: os.listdir(), os.path.getsize(), use a list of tuples
# YOUR CODE HERE:

import os
py_files = [(f, os.path.getsize(f)) for f in os.listdir('.') if f.endswith('.py')]
py_files.sort(key=lambda x: x[1], reverse=True)