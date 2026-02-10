# ============================================
# LESSON 3: Loops (Repeating Things)
# ============================================
# Run this file: python 03_loops.py

# --- LEARN ---

# FOR LOOP - when you know how many times to repeat

# range(5) gives: 0, 1, 2, 3, 4
print("Counting 0 to 4:")
for i in range(5):
    print(i)

# range(1, 6) gives: 1, 2, 3, 4, 5
print("\nCounting 1 to 5:")
for i in range(1, 6):
    print(i)

# range(0, 10, 2) gives: 0, 2, 4, 6, 8 (step by 2)
print("\nEven numbers:")
for i in range(0, 10, 2):
    print(i)

# Looping through a list
colors = ["red", "green", "blue"]
for color in colors:
    print(f"Color: {color}")

# Looping through a string
for letter in "Python":
    print(letter)

# WHILE LOOP - when you don't know how many times, repeat until condition is false
count = 1
while count <= 5:
    print(f"Count is: {count}")
    count += 1  # same as: count = count + 1

# break - exit the loop early
print("\nUsing break:")
for i in range(10):
    if i == 5:
        print("Found 5, stopping!")
        break
    print(i)

# continue - skip current iteration, go to next
print("\nUsing continue (skip even numbers):")
for i in range(10):
    if i % 2 == 0:
        continue  # skip this iteration
    print(i)  # only prints odd numbers

# Nested loops (loop inside a loop)
print("\nMultiplication table (1-3):")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")
    print("---")

# enumerate - get index AND value
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")


for i in range(1, 21):
    if i % 3 == 0:
        print(i)

total = 0
for i in range(1, 101):
    total += i

print(f"Sum of numbers from 1 to 100 is: {total}")

N = int(input("Enter a number: "))

for i in range(1, N + 1):
    print("*" * i)

for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

guess = int(input("Guess a number between 1 and 50: "))
import random
number_to_guess = random.randint(1, 50)
attempts = 0

while guess != number_to_guess:
    attempts +=1
    if guess < number_to_guess:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guess = int(input("Guess a number between 1 and 50: "))
print(f"Congratulations! You guessed the number in {attempts} attempts.")
# ============================================
# EXERCISES
# ============================================

# Exercise 1: Print all numbers from 1 to 20 that are divisible by 3.
# YOUR CODE HERE:


# Exercise 2: Calculate the sum of all numbers from 1 to 100.
# Print the result. (Answer should be 5050)
# YOUR CODE HERE:


# Exercise 3: Ask the user for a number N.
# Print a right triangle of stars:
# N = 4 should print:
# *
# **
# ***
# ****
# Hint: "*" * 3 gives "***"
# YOUR CODE HERE:


# Exercise 4: FizzBuzz! Print numbers 1 to 30, but:
# - If divisible by 3, print "Fizz"
# - If divisible by 5, print "Buzz"
# - If divisible by both 3 and 5, print "FizzBuzz"
# - Otherwise print the number
# YOUR CODE HERE:


# Exercise 5: Number guessing game
# Generate a random number between 1 and 50
# Let the user guess until they get it right
# Tell them "too high" or "too low" after each guess
# Count and display the number of attempts
# Hint: import random, then random.randint(1, 50)
# YOUR CODE HERE:
