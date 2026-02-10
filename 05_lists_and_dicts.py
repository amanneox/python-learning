# ============================================
# LESSON 5: Lists and Dictionaries
# ============================================
# Run this file: python 05_lists_and_dicts.py

# --- LEARN ---

# ---- LISTS ----
# Lists store multiple items in order. Use square brackets [].

fruits = ["apple", "banana", "cherry", "date"]

# Accessing items (index starts at 0)
print(fruits[0])    # apple (first item)
print(fruits[1])    # banana (second item)
print(fruits[-1])   # date (last item)

# Slicing (getting a portion)
print(fruits[1:3])  # ['banana', 'cherry'] (index 1 to 2)
print(fruits[:2])   # ['apple', 'banana'] (first 2)
print(fruits[2:])   # ['cherry', 'date'] (from index 2 onwards)

# Modifying lists
fruits.append("elderberry")   # add to end
fruits.insert(1, "blueberry") # insert at index 1
print(fruits)

fruits.remove("banana")       # remove by value
popped = fruits.pop()         # remove and return last item
print(f"Removed: {popped}")
print(fruits)

# Useful list operations
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Length: {len(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Max: {max(numbers)}")
print(f"Sorted: {sorted(numbers)}")
print(f"Count of 1: {numbers.count(1)}")

# List comprehension (creating lists in one line)
squares = [x ** 2 for x in range(1, 6)]
print(f"Squares: {squares}")  # [1, 4, 9, 16, 25]

even_numbers = [x for x in range(20) if x % 2 == 0]
print(f"Evens: {even_numbers}")


# ---- DICTIONARIES ----
# Dictionaries store key-value pairs. Use curly braces {}.

student = {
    "name": "Aman",
    "age": 20,
    "grade": "A",
    "subjects": ["Math", "Science", "English"]
}

# Accessing values by key
print(student["name"])
print(student["subjects"])

# Safer way to access (won't crash if key doesn't exist)
print(student.get("email", "Not found"))

# Adding/updating values
student["email"] = "aman@example.com"  # add new key
student["age"] = 21                     # update existing key
print(student)

# Removing
del student["grade"]

# Looping through dictionaries
print("\nAll student info:")
for key, value in student.items():
    print(f"  {key}: {value}")

# Just keys or just values
print(f"Keys: {list(student.keys())}")
print(f"Values: {list(student.values())}")

# Check if key exists
if "name" in student:
    print("Name exists!")

# Nested dictionary
school = {
    "class_a": {"students": 30, "teacher": "Mr. Smith"},
    "class_b": {"students": 25, "teacher": "Ms. Jones"},
}
print(f"Class A teacher: {school['class_a']['teacher']}")

books = ["1984", "To Kill a Mockingbird", "The Great Gatsby", "Pride and Prejudice", "The Catcher in the Rye"]
print(books[0])
print(books[2])
print(books[-1])

books.append("M")
books.remove("1984")
books.insert(1, "The Hobbit")
print(books)

number = [12, 45, 78, 23, 56, 89, 34, 67]
greater_than_50 = [x for x in number if x > 50]
print(greater_than_50)

doubled = [x * 2 for x in number]
print(doubled)

book = {
    "title" : "The Hobbit",
    "author" : "Tolkein",
    "pages" : 1000,
    "is_read" : True
}
print(f"Author:{book["author"]}, Book:{book['title']}, Pages:{book['pages']} ")


sentence = input("Enter a sentence\n")

words = sentence.split()
word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)

contacts = {}
contacts["Alice"] = "123-456-7890"
contacts["Bob"] = "987-654-3210"
name_to_lookup = input("Enter a name to look up: ")
if name_to_lookup in contacts:
    print(f"{name_to_lookup}'s phone number is: {contacts[name_to_lookup]}")
else:
    print("Contact not found")


# ============================================
# EXERCISES
# ============================================

# Exercise 1: Create a list of 5 of your favorite foods.
# Print the first, last, and middle items.
# Add a new food, remove one, and print the final list.
# YOUR CODE HERE:
fav_food = ["Pizza", "Sushi", "Tacos", "Pasta", "Ice Cream"]
print(fav_food[0])  # First item
print(fav_food[-1]) # Last item
print(fav_food[2])  # Middle item (index 2 for 5 items)
fav_food.append("Burger")  # Add new food
fav_food.remove("Tacos")  # Remove one food
print(fav_food)  # Final list

# Exercise 2: Given this list of numbers:
# numbers = [12, 45, 78, 23, 56, 89, 34, 67]
# Use list comprehension to create:
# a) A list of only numbers greater than 50
# b) A list of each number doubled
# YOUR CODE HERE:


# Exercise 3: Create a dictionary for a book with keys:
# title, author, year, pages, is_read
# Print a nice summary of the book.
# YOUR CODE HERE:


# Exercise 4: Word counter! Given a sentence, create a dictionary
# where keys are words and values are how many times they appear.
# sentence = "the cat sat on the mat the cat smiled"
# Expected: {"the": 3, "cat": 2, "sat": 1, "on": 1, "mat": 1, "smiled": 1}
# Hint: use .split() to break sentence into words
# YOUR CODE HERE:


# Exercise 5: Contact book
# Create a dictionary where keys are names and values are phone numbers.
# Write code that:
# a) Adds 3 contacts
# b) Asks the user for a name to look up
# c) Prints the phone number or "Contact not found"
# YOUR CODE HERE:
