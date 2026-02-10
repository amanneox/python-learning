# ============================================
# LESSON 6: File Handling (Reading & Writing Files)
# ============================================
# Run this file: python 06_file_handling.py

# --- LEARN ---

# Writing to a file
# "w" mode = write (creates file or overwrites existing)
with open("example.txt", "w") as file:
    file.write("Hello, this is line 1\n")
    file.write("This is line 2\n")
    file.write("And this is line 3\n")

print("File written successfully!")

# Reading entire file
with open("example.txt", "r") as file:
    content = file.read()
    print("--- Full content ---")
    print(content)

# Reading line by line
with open("example.txt", "r") as file:
    print("--- Line by line ---")
    for line in file:
        print(line.strip())  # strip() removes extra whitespace/newlines

# Reading into a list of lines
with open("example.txt", "r") as file:
    lines = file.readlines()
    print(f"\nNumber of lines: {len(lines)}")
    print(f"First line: {lines[0].strip()}")

# Appending to a file (adds to the end, doesn't overwrite)
# "a" mode = append
with open("example.txt", "a") as file:
    file.write("This line was appended!\n")

# Check if file exists before reading
import os

if os.path.exists("example.txt"):
    print("\nexample.txt exists!")
    print(f"File size: {os.path.getsize('example.txt')} bytes")
else:
    print("File not found!")

# Working with CSV-style data
# Writing
with open("students.txt", "w") as file:
    file.write("Name,Age,Grade\n")
    file.write("Aman,20,A\n")
    file.write("Sara,22,B\n")
    file.write("Raj,21,A\n")

# Reading and parsing
print("\n--- Student Records ---")
with open("students.txt", "r") as file:
    header = file.readline().strip()  # skip header
    for line in file:
        name, age, grade = line.strip().split(",")
        print(f"  {name} is {age} years old with grade {grade}")

# The 'with' keyword automatically closes the file for you
# It's the recommended way to work with files

with open("names.txt", "w") as file:
    file.write("Alice\n")
    file.write("Bob\n")
    file.write("Charlie\n")
    file.write("Diana\n")
    file.write("Eve\n")

import datetime

with open("diary.txt", "a") as file:
    today = datetime.date.today()
    entry = input("Write your diary entry for today:\n")
    file.write(f"{today}: {entry}\n")

with open("example.txt","r") as file:
    content = file.readlines()
    print(len(content))

    for line in content:
        words = line.split()
        print(f"Line has {len(words)} words.")
        characters = len(line)
        print(f"Line has {characters} characters.")    


# ============================================
# EXERCISES
# ============================================

# Exercise 1: Write a program that asks the user for 5 names
# and saves them to a file called "names.txt", one per line.
# Then read the file and print all the names.
# YOUR CODE HERE:


# Exercise 2: Create a simple diary/journal program:
# - Ask the user to write a diary entry
# - Append it to "diary.txt" with today's date
# - Hint: from datetime import date; today = date.today()
# YOUR CODE HERE:


# Exercise 3: Read "example.txt" and create a new file "uppercase.txt"
# that contains the same content but all in uppercase.
# YOUR CODE HERE:


# Exercise 4: Word counter from file
# Read "example.txt" and count:
# - Total number of lines
# - Total number of words
# - Total number of characters
# Print the results.
# YOUR CODE HERE:


# Exercise 5: Simple to-do list program
# The program should:
# a) Load existing todos from "todos.txt" (if it exists)
# b) Let the user add new todos
# c) Let the user view all todos
# d) Save todos back to the file
# Use a while loop with a menu: (1) View (2) Add (3) Quit
# YOUR CODE HERE:

# Cleanup the example files created during learning
# Uncomment the lines below when you're done:
# os.remove("example.txt")
# os.remove("students.txt")
