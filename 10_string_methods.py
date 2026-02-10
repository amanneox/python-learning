# ============================================
# LESSON 10: String Methods
# ============================================
# Run this file: python 10_string_methods.py

# --- LEARN ---

# Strings in Python are powerful. They have MANY built-in methods.

text = "  Hello, World! Welcome to Python.  "

# ---- CASE METHODS ----
print("Hello".upper())       # HELLO
print("Hello".lower())       # hello
print("hello world".title())  # Hello World
print("hello world".capitalize())  # Hello world
print("Hello".swapcase())    # hELLO

# ---- WHITESPACE ----
print(text.strip())    # removes spaces from both ends
print(text.lstrip())   # removes from left only
print(text.rstrip())   # removes from right only

# ---- FINDING & CHECKING ----
msg = "Python is awesome and Python is fun"

print(msg.find("Python"))      # 0 (first occurrence index)
print(msg.find("awesome"))     # 10
print(msg.find("Java"))        # -1 (not found)
print(msg.count("Python"))     # 2 (how many times)
print(msg.index("awesome"))    # 10 (like find, but errors if not found)

# Boolean checks
print("hello123".isalnum())    # True (letters and numbers only)
print("hello".isalpha())       # True (letters only)
print("12345".isdigit())       # True (digits only)
print("hello".islower())       # True
print("HELLO".isupper())       # True
print("   ".isspace())         # True

# Starts/ends with
print(msg.startswith("Python"))  # True
print(msg.endswith("fun"))       # True

# ---- REPLACING & SPLITTING ----
# Replace
print(msg.replace("Python", "Java"))  # Java is awesome and Java is fun
print(msg.replace("Python", "Java", 1))  # replace only first occurrence

# Split - breaks string into a list
sentence = "apple,banana,cherry,date"
fruits = sentence.split(",")
print(fruits)  # ['apple', 'banana', 'cherry', 'date']

words = "Hello World Python".split()  # splits by whitespace by default
print(words)  # ['Hello', 'World', 'Python']

# Join - opposite of split, combines list into string
fruits = ["apple", "banana", "cherry"]
result = ", ".join(fruits)
print(result)  # apple, banana, cherry

result = " -> ".join(fruits)
print(result)  # apple -> banana -> cherry

# ---- SLICING ----
# string[start:end:step]
text = "Python"

print(text[0])       # P (first character)
print(text[-1])      # n (last character)
print(text[0:3])     # Pyt (index 0 to 2)
print(text[2:])      # thon (from index 2 to end)
print(text[:3])      # Pyt (start to index 2)
print(text[::2])     # Pto (every 2nd character)
print(text[::-1])    # nohtyP (reversed!)

# ---- FORMATTING ----
# f-strings (best way)
name = "Aman"
age = 20
print(f"Name: {name}, Age: {age}")

# Padding and alignment
print(f"{'left':<20}|")    # left aligned, 20 chars wide
print(f"{'right':>20}|")   # right aligned
print(f"{'center':^20}|")  # centered

# Number formatting
pi = 3.14159265
print(f"Pi: {pi:.2f}")      # 3.14 (2 decimal places)
print(f"Pi: {pi:.4f}")      # 3.1416 (4 decimal places)

big = 1000000
print(f"Big: {big:,}")      # 1,000,000 (with commas)
print(f"Percent: {0.856:.1%}")  # 85.6%

# ---- USEFUL STRING TRICKS ----
# Multiply strings
print("-" * 30)       # ------------------------------
print("Ha" * 3)       # HaHaHa

# Check substring
print("py" in "python")   # True
print("java" in "python") # False

# Multi-line strings
poem = """Roses are red,
Violets are blue,
Python is great,
And so are you."""
print(poem)

# Raw strings (ignore escape characters)
path = r"C:\Users\name\folder"  # r prefix = raw
print(path)  # C:\Users\name\folder (no errors)


# ============================================
# EXERCISES
# ============================================

# Exercise 1: Write a function `clean_text(text)` that:
# - Removes leading/trailing whitespace
# - Converts to lowercase
# - Replaces multiple spaces with single space
# Test: clean_text("  Hello   World  ") -> "hello world"
# Hint: use .split() then " ".join()
# YOUR CODE HERE:

def clean_text(text):
    return " ".join(text.strip().lower().split())

print(clean_text("  Hello  World  "))
# Exercise 2: Write a function `is_valid_email(email)` that checks:
# - Contains exactly one "@"
# - Has text before and after "@"
# - The part after "@" contains a "."
# Don't use regex, just string methods.
# YOUR CODE HERE:
def is_valid_email(email):
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if not local or not domain or "." not in domain:
        return False
    return True
    

# Exercise 3: Write a function `censor(text, word)` that replaces
# a word with asterisks of the same length.
# Example: censor("I love pizza and pizza is great", "pizza")
# Returns: "I love ***** and ***** is great"
# YOUR CODE HERE:
def censor(text, word):
    return text.replace(word, "*" * len(word))

# Exercise 4: Write a function `title_case(text)` that capitalizes
# the first letter of each word BUT keeps small words lowercase:
# Small words: "a", "an", "the", "in", "on", "at", "to", "for", "of"
# The first word should always be capitalized.
# Example: title_case("the lord of the rings") -> "The Lord of the Rings"
# YOUR CODE HERE:
def title_case(text):
    small_words = {"a", "an", "the", "in", "on", "at", "to", "for", "of"}
    words = text.split()
    titled = []
    for i, word in enumerate(words):
        if i == 0 or word.lower() not in small_words:
            titled.append(word.capitalize())
        else:
            titled.append(word.lower())
    return " ".join(titled)

# Exercise 5: Caesar cipher!
# Write encode(text, shift) and decode(text, shift) functions.
# Shift each letter by 'shift' positions in the alphabet.
# Example: encode("hello", 3) -> "khoor"
# Only shift letters (a-z, A-Z), leave spaces/numbers unchanged.
# Hint: use ord() to get ASCII code, chr() to convert back
#   ord('a') = 97, chr(97) = 'a'
# YOUR CODE HERE:
