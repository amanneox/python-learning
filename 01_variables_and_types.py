# ============================================
# LESSON 1: Variables and Data Types
# ============================================
# Run this file: python 01_variables_and_types.py

# --- LEARN ---

# Strings (text) - use quotes
first_name = "Aman"
last_name = "Adhikari"
full_name = first_name + " " + last_name  # combining strings
print("Full name:", full_name)

# Integers (whole numbers)
age = 20
year = 2026
print("Age:", age)

# Floats (decimal numbers)
price = 9.99
temperature = 36.6
print("Price:", price)

# Booleans (True or False)
is_student = True
is_raining = False
print("Student?", is_student)

# type() tells you what type a variable is
print(type(first_name))  # <class 'str'>
print(type(age))          # <class 'int'>
print(type(price))        # <class 'float'>
print(type(is_student))   # <class 'bool'>

# String formatting (f-strings) - the modern way
print(f"My name is {first_name} and I am {age} years old")

# Converting types
num_str = "42"
num_int = int(num_str)     # string to integer
num_float = float(num_str) # string to float
back_to_str = str(num_int) # integer to string

print(f"String: {num_str}, Integer: {num_int}, Float: {num_float}")

fav_move = "Once Upon a Time in Hollywood"
rating = 8.5
would_watch_again = True
print(f"My favorite movie is '{fav_move}' with a rating of {rating}/10. Would I watch it again? {would_watch_again}")

x =  10
y = 3
print(f"Sum: {x + y}, Difference: {x - y}, Product: {x * y}, Division: {x / y}")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello {name}, you will be {age + 1} next year!")

birth_year = 2006
current_year = 2026
print(f"You are {current_year - birth_year} years old.")

print("The price is " + str(9.99)) 

# ============================================
# EXERCISES - Try these yourself!
# ============================================

# Exercise 1: Create variables for your favorite movie, its rating (out of 10),
# and whether you'd watch it again. Print them all.
# YOUR CODE HERE:


# Exercise 2: Create two number variables. Print their sum, difference,
# product, and division.
# YOUR CODE HERE:


# Exercise 3: Ask the user for their name and age using input().
# Print a message like "Hello Aman, you will be 21 next year!"
# Hint: input() always returns a string, so convert age with int()
# YOUR CODE HERE:


# Exercise 4: Create a variable with your birth year.
# Calculate your age from it and print it.
# Hint: current_year = 2026
# YOUR CODE HERE:


# Exercise 5: Try this and see what happens:
# print("The price is " + 9.99)
# Why does it fail? Fix it using str() or f-strings.
# YOUR CODE HERE:
