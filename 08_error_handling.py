# ============================================
# LESSON 8: Error Handling (Try/Except)
# ============================================
# Run this file: python 08_error_handling.py

# --- LEARN ---

# Errors (exceptions) crash your program. Error handling lets you
# deal with them gracefully instead of crashing.

# Without error handling, this would crash:
# number = int("hello")  # ValueError!

# Basic try/except
try:
    number = int("hello")
except ValueError:
    print("That's not a valid number!")

# Catching specific errors
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Catching multiple error types
try:
    my_list = [1, 2, 3]
    print(my_list[10])  # IndexError
except IndexError:
    print("Index out of range!")
except ValueError:
    print("Value error!")

# Catch-all (catches any error)
try:
    x = int("abc")
except Exception as e:
    print(f"Something went wrong: {e}")
    print(f"Error type: {type(e).__name__}")

# try/except/else/finally
try:
    number = int("42")
except ValueError:
    print("Not a number!")
else:
    # Runs ONLY if no error occurred
    print(f"Success! Number is {number}")
finally:
    # Runs ALWAYS, error or not
    print("This always runs")

# Practical example: safe input
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number!")

# Practical example: safe file reading
def read_file_safe(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found!")
        return None

content = read_file_safe("nonexistent.txt")  # won't crash

# Practical example: safe dictionary access
data = {"name": "Aman", "age": 20}

try:
    print(data["email"])
except KeyError:
    print("Key 'email' not found in dictionary")

# Common error types to know:
# ValueError    - wrong type of value (int("abc"))
# TypeError     - wrong type ("2" + 2)
# IndexError    - list index out of range
# KeyError      - dictionary key not found
# FileNotFoundError - file doesn't exist
# ZeroDivisionError - division by zero
# AttributeError    - object doesn't have that method/property


# ============================================
# EXERCISES
# ============================================
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        return None
    except TypeError:
        print("Both inputs must be numbers!")
        return None
# Exercise 1: Write a function `safe_divide(a, b)` that divides a by b.
# Handle ZeroDivisionError and return None if division by zero.
# Also handle TypeError (in case someone passes a string).
# YOUR CODE HERE:


# Exercise 2: Write a program that keeps asking the user for numbers
# and adds them to a list. If they type "done", print the sum and average.
# Handle ValueError if they type something that's not a number or "done".
# YOUR CODE HERE:

def get_numbers():
    numbers = []
    while True:
        user_input = input("Enter a number (or 'done' to finish): ")
        if user_input.lower() == "done":
            break
        try:
            num = float(user_input)
            numbers.append(num)
        except ValueError:
            print("That's not a valid number!")
    if numbers:
        total = sum(numbers)
        average = total / len(numbers)
        print(f"Sum: {total}, Average: {average}")
    else:
        print("No numbers entered.")
# Exercise 3: Write a function `safe_list_access(lst, index)` that
# returns the item at the given index, or "Index out of range" if invalid.
# Use try/except.
# YOUR CODE HERE:


# Exercise 4: Create a simple login system:
# Store usernames and passwords in a dictionary.
# Ask user to login. Give them 3 attempts.
# Handle any errors that might occur.
# YOUR CODE HERE:
def login_system():
    users = {"admin": "password123", "user1": "abc123"}
    attempts = 3 
    try:
        while attempts > 0:
            username = input("Username: ")
            password = input("Password: ")
            if username in users and users[username] == password:
                print("Login successful!")
                return True
            else:
                attempts -= 1
                print(f"Invalid credentials. Attempts left: {attempts}")
    except ValueError:
        print("An error occurred during login.")            
    except Exception as e:
        print(f"An error occurred: {e}")