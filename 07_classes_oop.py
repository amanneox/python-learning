# ============================================
# LESSON 7: Classes and OOP (Object-Oriented Programming)
# ============================================
# Run this file: python 07_classes_oop.py

# --- LEARN ---

# A class is a blueprint for creating objects.
# Think of it like a cookie cutter - the class is the cutter,
# and each cookie you make is an object.

# Simple class
class Dog:
    def __init__(self, name, breed, age):
        # __init__ runs when you create a new Dog
        # self refers to the specific dog being created
        self.name = name
        self.breed = breed
        self.age = age

    def bark(self):
        print(f"{self.name} says: Woof!")

    def describe(self):
        print(f"{self.name} is a {self.age}-year-old {self.breed}")

# Creating objects (instances)
dog1 = Dog("Buddy", "Golden Retriever", 3)
dog2 = Dog("Max", "German Shepherd", 5)

dog1.bark()        # Buddy says: Woof!
dog2.describe()    # Max is a 5-year-old German Shepherd

# Accessing attributes
print(f"Dog's name: {dog1.name}")
dog1.age = 4  # you can change attributes
print(f"New age: {dog1.age}")


# Class with more features
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}")
        else:
            print("Deposit amount must be positive!")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        elif amount <= 0:
            print("Withdrawal amount must be positive!")
        else:
            self.balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.balance}")

    def get_balance(self):
        return self.balance

    def __str__(self):
        # This controls what print() shows for this object
        return f"Account({self.owner}, ${self.balance})"

# Using the class
account = BankAccount("Aman", 100)
print(account)          # Account(Aman, $100)
account.deposit(50)     # Deposited $50. New balance: $150
account.withdraw(30)    # Withdrew $30. New balance: $120
account.withdraw(200)   # Insufficient funds!


# INHERITANCE - creating a class based on another class
class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        print(f"{self.name} says {self.sound}!")

    def describe(self):
        print(f"I am {self.name}")

# Cat inherits from Animal
class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, "Meow")  # call parent's __init__
        self.color = color

    def purr(self):
        print(f"{self.name} is purring...")

# Bird inherits from Animal
class Bird(Animal):
    def __init__(self, name, can_fly=True):
        super().__init__(name, "Tweet")
        self.can_fly = can_fly

    def fly(self):
        if self.can_fly:
            print(f"{self.name} is flying!")
        else:
            print(f"{self.name} can't fly")

cat = Cat("Whiskers", "orange")
cat.speak()      # Whiskers says Meow! (inherited from Animal)
cat.purr()       # Whiskers is purring... (Cat's own method)
cat.describe()   # I am Whiskers (inherited)

bird = Bird("Tweety")
bird.speak()     # Tweety says Tweet!
bird.fly()       # Tweety is flying!

penguin = Bird("Penguin", can_fly=False)
penguin.fly()    # Penguin can't fly


class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades

    def average(self):
        return (sum + x for x in self.grades)/len(self.grades)

    def is_passing(self):
        if self.average() >=60:
            return True
        else:
            return False

# ============================================
# EXERCISES
# ============================================

# Exercise 1: Create a class called `Student` with:
# - Attributes: name, age, grades (a list of numbers)
# - Method: average() - returns the average grade
# - Method: is_passing() - returns True if average >= 60
# - Method: __str__() - returns a nice string representation
# Create 2 students and test all methods.
# YOUR CODE HERE:


# Exercise 2: Create a class called `Rectangle` with:
# - Attributes: width, height
# - Methods: area(), perimeter()
# - Method: is_square() - returns True if width == height
# - Method: __str__() - returns "Rectangle(w x h)"
# YOUR CODE HERE:


# Exercise 3: Create a class `TodoList` with:
# - A list to store tasks
# - add_task(task) - add a task
# - complete_task(index) - remove task by index
# - show_tasks() - display all tasks with numbers
# - __str__() - show count of tasks
# YOUR CODE HERE:


# Exercise 4: Inheritance challenge
# Create a base class `Vehicle` with: make, model, year, speed=0
# Methods: accelerate(amount), brake(amount), describe()
# Create child classes:
# - `Car` with: num_doors
# - `Motorcycle` with: has_sidecar (True/False)
# Each child should have a __str__ method
# YOUR CODE HERE:


# Exercise 5: Build a simple RPG character system
# Base class `Character`: name, health=100, attack_power=10
# Methods: attack(other_character), take_damage(amount), is_alive(), __str__
# Child classes:
# - `Warrior`: higher health (150), higher attack (15)
# - `Mage`: lower health (80), can cast_spell(other) for 25 damage
# Create characters and simulate a battle!
# YOUR CODE HERE:
