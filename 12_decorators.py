# ============================================
# LESSON 12: Decorators
# ============================================
# Run this file: python 12_decorators.py
#
# Decorators let you "wrap" a function to add behavior
# before/after it runs — without changing the function itself.
# They're used everywhere in Python: Flask, Django, logging, etc.

# --- LEARN ---

# ---- FIRST: FUNCTIONS ARE OBJECTS ----
# In Python, functions can be passed around like any other value.

def greet(name):
    return f"Hello, {name}!"

# Assign a function to a variable
say_hello = greet
print(say_hello("Aman"))  # Hello, Aman!

# Pass a function as an argument
def call_twice(func, arg):
    print(func(arg))
    print(func(arg))

call_twice(greet, "World")


# ---- FUNCTIONS INSIDE FUNCTIONS ----
# A function can define and return another function.

def make_greeter(greeting):
    def greeter(name):
        return f"{greeting}, {name}!"
    return greeter

hello = make_greeter("Hello")
namaste = make_greeter("Namaste")

print(hello("Aman"))     # Hello, Aman!
print(namaste("Aman"))   # Namaste, Aman!


# ---- YOUR FIRST DECORATOR ----
# A decorator is a function that takes a function and returns
# a new (enhanced) function.

def my_decorator(func):
    def wrapper():
        print("--- Before the function ---")
        func()
        print("--- After the function ---")
    return wrapper

# Using it manually:
def say_hi():
    print("Hi!")

decorated_say_hi = my_decorator(say_hi)
decorated_say_hi()
# Output:
#   --- Before the function ---
#   Hi!
#   --- After the function ---


# ---- THE @ SYNTAX (SUGAR) ----
# Python gives us a shortcut: the @ symbol

@my_decorator
def say_goodbye():
    print("Goodbye!")

# This is EXACTLY the same as: say_goodbye = my_decorator(say_goodbye)
print()
say_goodbye()
# Output:
#   --- Before the function ---
#   Goodbye!
#   --- After the function ---


# ---- DECORATORS WITH ARGUMENTS ----
# Most functions take arguments. Use *args and **kwargs to handle any.

def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Calling: {func.__name__}({args}, {kwargs})")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return wrapper

@log_call
def add(a, b):
    return a + b

@log_call
def greet_person(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print()
add(3, 5)
# Calling: add((3, 5), {})
# Result: 8

print()
greet_person("Aman", greeting="Namaste")
# Calling: greet_person(('Aman',), {'greeting': 'Namaste'})
# Result: Namaste, Aman!


# ---- PRACTICAL EXAMPLE: TIMER DECORATOR ----
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.5)  # Simulate slow work
    return "Done!"

print()
print(slow_function())


# ---- PRACTICAL EXAMPLE: RETRY DECORATOR ----
import random

def retry(max_attempts=3):
    """Decorator that retries a function if it raises an exception."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  Attempt {attempt} failed: {e}")
                    if attempt == max_attempts:
                        print(f"  All {max_attempts} attempts failed!")
                        raise
        return wrapper
    return decorator

@retry(max_attempts=5)
def unreliable_api():
    """Simulates an API that sometimes fails."""
    if random.random() < 0.7:  # 70% chance of failure
        raise ConnectionError("Server not responding")
    return "Success!"

print("\nCalling unreliable API:")
try:
    result = unreliable_api()
    print(f"Got: {result}")
except ConnectionError:
    print("API call ultimately failed.")


# ---- PRESERVING FUNCTION IDENTITY ----
# Problem: decorators replace your function with 'wrapper'
# functools.wraps fixes this.

from functools import wraps

def smart_decorator(func):
    @wraps(func)  # <-- This preserves the original function's name & docstring
    def wrapper(*args, **kwargs):
        """Wrapper docstring."""
        return func(*args, **kwargs)
    return wrapper

@smart_decorator
def example():
    """This is the example function."""
    pass

# Without @wraps: example.__name__ would be "wrapper"
# With @wraps: it correctly shows "example"
print(f"\nFunction name: {example.__name__}")      # example
print(f"Function doc: {example.__doc__}")           # This is the example function.


# ---- STACKING DECORATORS ----
# You can apply multiple decorators to one function.
# They apply from bottom to top.

def bold(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"
    return wrapper

def italic(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<i>{func(*args, **kwargs)}</i>"
    return wrapper

@bold
@italic
def say(text):
    return text

# italic is applied first, then bold wraps the result
print(f"\nStacked: {say('Hello')}")  # <b><i>Hello</i></b>


# ---- REAL-WORLD USE CASES ----
# Here's a decorator that checks if a user is authorized:

def require_auth(func):
    @wraps(func)
    def wrapper(user, *args, **kwargs):
        if not user.get("logged_in"):
            print(f"Access denied for {user.get('name', 'unknown')}")
            return None
        return func(user, *args, **kwargs)
    return wrapper

@require_auth
def view_dashboard(user):
    return f"Welcome to the dashboard, {user['name']}!"

print()
admin = {"name": "Aman", "logged_in": True}
guest = {"name": "Guest", "logged_in": False}

print(view_dashboard(admin))   # Welcome to the dashboard, Aman!
print(view_dashboard(guest))   # Access denied for Guest


# ============================================
# EXERCISES
# ============================================

# Exercise 1: Create a decorator called `shout` that converts
# the return value of a function to UPPERCASE.
# Test it:
#   @shout
#   def whisper(text):
#       return text
#   print(whisper("hello"))  # Should print: HELLO
# YOUR CODE HERE:
def shout(func):
    @wraps(func)
    def wrapper(text, *args, **kwargs):
        return text.upper()
    return wrapper
    
@shout
def whisper(text):
    return text
print(whisper("hello"))
# Exercise 2: Create a decorator called `count_calls` that tracks
# how many times a function has been called.
# Hint: You can add attributes to the wrapper function.
# Test it:
#   @count_calls
#   def say_hello():
#       print("Hello!")
#   say_hello()
#   say_hello()
#   say_hello()
#   print(f"Called {say_hello.call_count} times")  # Called 3 times
# YOUR CODE HERE:
def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper

@count_calls
def say_hello():
    print("Hello")

say_hello()
say_hello()
say_hello()
print(f"Called {say_hello.call_count} times")


# Exercise 3: Create a decorator called `cache` that remembers
# previous results (memoization). If the function is called with
# the same arguments, return the cached result instead of recalculating.
# Test it:
#   @cache
#   def slow_square(n):
#       time.sleep(1)  # Simulate slow work
#       return n ** 2
#   print(slow_square(4))  # Takes 1 second (calculating)
#   print(slow_square(4))  # Instant! (cached)
#   print(slow_square(5))  # Takes 1 second (new argument)
#   print(slow_square(5))  # Instant! (cached)
# YOUR CODE HERE:
def cache(func):
    cache_dict = {}
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Create a hashable key from args and kwargs
        key = (args, tuple(sorted(kwargs.items())))
        # Check if result is cached
        if key in cache_dict:
            return cache_dict[key]
        # Call function, cache result, and return it
        result = func(*args, **kwargs)
        cache_dict[key] = result
        return result
    return wrapper

@cache
def slow_square(n):
    time.sleep(1)
    return n ** 2

print(slow_square(4))  # Takes 1 second (calculating)
print(slow_square(4))  # Instant! (cached)
print(slow_square(5))  # Takes 1 second (new argument)
print(slow_square(5))  # Instant! (cached)


# Exercise 4: Create a decorator `validate_types` that takes
# expected types and checks the arguments before calling the function.
# Hint: This is a decorator that takes arguments (like retry above).
# Test it:
#   @validate_types(int, int)
#   def multiply(a, b):
#       return a * b
#   print(multiply(3, 4))       # 12
#   print(multiply("3", 4))     # Should print an error message
# YOUR CODE HERE:


# Exercise 5: Create TWO decorators and stack them:
#   @add_greeting    -> prepends "Hello! " to the result
#   @add_farewell    -> appends " Goodbye!" to the result
# Test with:
#   @add_greeting
#   @add_farewell
#   def get_message(name):
#       return f"Nice to meet you, {name}."
#   print(get_message("Aman"))
#   # Should print: Hello! Nice to meet you, Aman. Goodbye!
# YOUR CODE HERE:
