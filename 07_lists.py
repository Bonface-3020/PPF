# Lists in Python
# Lists are ordered, mutable collections of items

# Creating a list
fruits = ["Apple", "Banana", "Cherry", "Date"]
print("List:", fruits)

# Accessing list elements
print("First element:", fruits[0])
print("Last element:", fruits[-1])
print("Second element:", fruits[1])

# List length
print("Length:", len(fruits))

# Adding elements
fruits.append("Elderberry")
print("After append:", fruits)

fruits.insert(1, "Blueberry")
print("After insert:", fruits)

# Removing elements
fruits.remove("Blueberry")
print("After remove:", fruits)

popped = fruits.pop()
print("Popped element:", popped)
print("List after pop:", fruits)

# Modifying elements
fruits[0] = "Avocado"
print("After modification:", fruits)

# List slicing
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("First 3:", numbers[0:3])
print("Last 3:", numbers[-3:])
print("Every 2nd element:", numbers[::2])

# List methods
numbers = [3, 1, 4, 1, 5]
print("Original:", numbers)
numbers.sort()
print("Sorted:", numbers)

numbers.reverse()
print("Reversed:", numbers)

# Copying lists
original = [1, 2, 3]
copy = original.copy()
copy.append(4)
print("Original:", original)
print("Copy:", copy)

# List comprehension
squares = [x**2 for x in range(1, 6)]
print("Squares:", squares)
