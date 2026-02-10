# ============================================
# LESSON 11: Lambda, Map, Filter & Functional Programming
# ============================================
# Run this file: python 11_lambda_map_filter.py

# --- LEARN ---

# ---- LAMBDA FUNCTIONS ----
# A lambda is a small anonymous (unnamed) function in one line.
# Syntax: lambda arguments: expression

# Regular function:
def add(a, b):
    return a + b

# Same thing as lambda:
add_lambda = lambda a, b: a + b

print(add(3, 5))         # 8
print(add_lambda(3, 5))  # 8

# More examples
square = lambda x: x ** 2
print(square(4))  # 16

is_even = lambda x: x % 2 == 0
print(is_even(4))   # True
print(is_even(7))   # False

full_name = lambda first, last: f"{first} {last}"
print(full_name("Aman", "Adhikari"))


# ---- MAP ----
# map(function, iterable) - applies a function to every item
# Returns a map object (convert to list to see results)

numbers = [1, 2, 3, 4, 5]

# Double each number
doubled = list(map(lambda x: x * 2, numbers))
print(f"Doubled: {doubled}")  # [2, 4, 6, 8, 10]

# Square each number
squares = list(map(lambda x: x ** 2, numbers))
print(f"Squares: {squares}")  # [1, 4, 9, 16, 25]

# Convert list of strings to uppercase
names = ["aman", "sara", "raj"]
upper_names = list(map(str.upper, names))
print(f"Upper: {upper_names}")  # ['AMAN', 'SARA', 'RAJ']

# Convert strings to integers
str_nums = ["1", "2", "3", "4"]
int_nums = list(map(int, str_nums))
print(f"Integers: {int_nums}")  # [1, 2, 3, 4]

# map with multiple lists
a = [1, 2, 3]
b = [10, 20, 30]
sums = list(map(lambda x, y: x + y, a, b))
print(f"Sums: {sums}")  # [11, 22, 33]


# ---- FILTER ----
# filter(function, iterable) - keeps items where function returns True

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Keep only even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens: {evens}")  # [2, 4, 6, 8, 10]

# Keep numbers greater than 5
big = list(filter(lambda x: x > 5, numbers))
print(f"Greater than 5: {big}")  # [6, 7, 8, 9, 10]

# Filter strings
words = ["hello", "hi", "hey", "world", "howdy", "hola"]
h_words = list(filter(lambda w: w.startswith("h"), words))
print(f"H words: {h_words}")  # ['hello', 'hi', 'hey', 'howdy', 'hola']

# Filter with length
long_words = list(filter(lambda w: len(w) > 3, words))
print(f"Long words: {long_words}")  # ['hello', 'world', 'howdy', 'hola']


# ---- COMBINING MAP AND FILTER ----
# Get squares of even numbers only

numbers = range(1, 11)

# Step by step:
evens = filter(lambda x: x % 2 == 0, numbers)    # filter evens
squares_of_evens = list(map(lambda x: x ** 2, evens))  # square them
print(f"Squares of evens: {squares_of_evens}")  # [4, 16, 36, 64, 100]

# Same thing with list comprehension (often cleaner):
result = [x ** 2 for x in range(1, 11) if x % 2 == 0]
print(f"Same with comprehension: {result}")


# ---- SORTED WITH KEY ----
# sorted() can use a lambda as a sorting key

students = [
    {"name": "Aman", "grade": 85},
    {"name": "Sara", "grade": 92},
    {"name": "Raj", "grade": 78},
    {"name": "Priya", "grade": 95},
]

# Sort by grade
by_grade = sorted(students, key=lambda s: s["grade"])
print("\nSorted by grade (ascending):")
for s in by_grade:
    print(f"  {s['name']}: {s['grade']}")

# Sort by grade descending
by_grade_desc = sorted(students, key=lambda s: s["grade"], reverse=True)
print("\nSorted by grade (descending):")
for s in by_grade_desc:
    print(f"  {s['name']}: {s['grade']}")

# Sort strings by length
words = ["banana", "pie", "apple", "kiwi", "strawberry"]
by_length = sorted(words, key=lambda w: len(w))
print(f"\nSorted by length: {by_length}")

# Sort by last character
by_last = sorted(words, key=lambda w: w[-1])
print(f"Sorted by last char: {by_last}")


# ---- REDUCE ----
# reduce(function, iterable) - reduces a list to a single value
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# Sum all numbers: ((((1+2)+3)+4)+5)
total = reduce(lambda a, b: a + b, numbers)
print(f"\nSum with reduce: {total}")  # 15

# Find maximum
maximum = reduce(lambda a, b: a if a > b else b, numbers)
print(f"Max with reduce: {maximum}")  # 5

# Concatenate strings
words = ["Python", " ", "is", " ", "awesome"]
sentence = reduce(lambda a, b: a + b, words)
print(f"Joined: {sentence}")


# ---- MAP vs LIST COMPREHENSION ----
# Both achieve the same result. Use whichever is more readable.

numbers = [1, 2, 3, 4, 5]

# These are equivalent:
result1 = list(map(lambda x: x ** 2, numbers))
result2 = [x ** 2 for x in numbers]

# These are equivalent:
result3 = list(filter(lambda x: x > 3, numbers))
result4 = [x for x in numbers if x > 3]

# General rule:
# - Simple transformations -> list comprehension (more Pythonic)
# - Complex logic or reusable functions -> map/filter
# - Need lazy evaluation (memory efficiency) -> map/filter


# ============================================
# EXERCISES
# ============================================

# Exercise 1: Given a list of temperatures in Celsius:
# temps_c = [0, 20, 37, 100, -40]
# Use map() with a lambda to convert them all to Fahrenheit.
# Formula: F = C * 9/5 + 32
# YOUR CODE HERE:
temps_c = [0 , 20, 37, 100, -40]
temps_f = list(map(lambda c: c * 9/5 + 32, temps_c))

# Exercise 2: Given a list of numbers:
# nums = [12, 5, 23, 1, 45, 8, 33, 17, 6, 50, 2, 29]
# Use filter() to get:
# a) Numbers divisible by 3
# b) Numbers between 10 and 30
# c) Odd numbers greater than 10
# YOUR CODE HERE:
nums = [12, 5, 23, 1, 45, 8, 33, 17, 6, 50, 2, 29]
nums1 = list(filter(lambda x: x % 3 == 0 , nums))
nums2 = list(filter(lambda x: x > 10 and x < 30 , nums))
nums3 = list(filter(lambda x : x % 2 !=0 and x > 10, nums))
# Exercise 3: Given a list of names:
# names = ["aman adhikari", "john doe", "jane smith", "bob brown"]
# Use map() to:
# a) Convert all to title case
# b) Extract just the first names
# c) Create email addresses: first.last@email.com
# YOUR CODE HERE:
names = ["aman adhikari", "john doe", "jane smith", "bob brown"]
upper = list(map(lambda name : name.upper(), names))
first_names = list(map(lambda name: name.split()[0] , names))

# Exercise 4: Chain map and filter together:
# Given: prices = [10.5, 25.0, 3.99, 50.0, 15.75, 8.0, 42.0]
# a) Filter prices above $10
# b) Apply a 20% discount to the filtered prices
# c) Round to 2 decimal places
# Do it in one line using map and filter!
# YOUR CODE HERE:
prices = [10.5, 25.0, 3.99, 50.0, 15.75, 8.0, 42.0]
discount = list(map( lambda d : round(d* 0.8, 2), list(filter(lambda x : x > 10, prices))))
print(discount)
# Exercise 5: Use sorted() with a lambda key:
# students = [("Aman", 85), ("Sara", 92), ("Raj", 78), ("Priya", 95), ("Ali", 85)]
# a) Sort by score (ascending)
# b) Sort by score (descending)
# c) Sort by name alphabetically
# d) Sort by score, then by name for ties (Aman and Ali both have 85)
# YOUR CODE HERE:


# Exercise 6: Use reduce() to:
# a) Find the product of all numbers in [1, 2, 3, 4, 5] (should be 120)
# b) Find the longest string in ["hi", "hello", "hey", "howdy"]
# c) Flatten a list of lists: [[1,2], [3,4], [5,6]] -> [1,2,3,4,5,6]
# YOUR CODE HERE:
numbers = [1,2,3,4,5]
product = reduce(lambda x , y : x * y , numbers)
print(product)
words = ["hi", "hello", "hey", "howdy"]
longest = reduce(lambda x,y: x if len(x) >= len(y) else y, words)
print(longest)

non_flat = [[1,2], [3,4], [5,6]]

flat = reduce(lambda x , y: x + y, non_flat )