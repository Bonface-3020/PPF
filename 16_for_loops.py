# For Loops in Python
# Used to iterate over sequences (lists, tuples, strings, etc.)

# Basic for loop with list
fruits = ["Apple", "Banana", "Cherry"]
for fruit in fruits:
    print(fruit)

# For loop with string
text = "Python"
print("Characters in 'Python':")
for char in text:
    print(char)

# For loop with range
print("Numbers 0 to 4:")
for i in range(5):
    print(i)

# For loop with range (start, end)
print("Numbers 2 to 5:")
for i in range(2, 6):
    print(i)

# For loop with range (start, end, step)
print("Even numbers 0 to 10:")
for i in range(0, 11, 2):
    print(i)

# For loop with tuple
colors = ("Red", "Green", "Blue")
for color in colors:
    print(color)

# For loop with dictionary
person = {"name": "John", "age": 30, "city": "New York"}
for key in person:
    print(f"{key}: {person[key]}")

# For loop with enumerate (get index and value)
fruits = ["Apple", "Banana", "Cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Nested for loops
print("Multiplication table:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}", end="  ")
    print()

# For loop with break
print("Search for 'Cherry':")
for fruit in ["Apple", "Banana", "Cherry", "Date"]:
    if fruit == "Cherry":
        print(f"Found {fruit}!")
        break
    print(fruit)

# For loop with continue
print("Skip even numbers:")
for i in range(1, 6):
    if i % 2 == 0:
        continue
    print(i)

# For loop with else
print("Searching for 'Grape':")
for fruit in ["Apple", "Banana", "Cherry"]:
    if fruit == "Grape":
        print("Found!")
        break
    print(fruit)
else:
    print("Not found in list")

# List comprehension (compact for loop)
squares = [x**2 for x in range(1, 6)]
print("Squares:", squares)

# Practical example: Sum all numbers
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print(f"Sum: {total}")
