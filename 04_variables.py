# Variables in Python
# Variables are containers for storing data values
# Python doesn't require declaring variable type explicitly

# Creating variables
name = "John"
age = 25
height = 5.9
is_student = True

# Printing variables
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)

# Variable naming conventions
# - Use lowercase with underscores (snake_case)
first_name = "Alice"
last_name = "Smith"
phone_number = "123-456-7890"

# Multiple assignment
x = y = z = 10
print(x, y, z)

# Swapping values
a = 5
b = 10
print("Before swap - a:", a, "b:", b)
a, b = b, a
print("After swap - a:", a, "b:", b)

# Unpacking
values = [1, 2, 3]
p, q, r = values
print("p:", p, "q:", q, "r:", r)

# Constants (by convention, use UPPERCASE)
PI = 3.14159
MAX_SIZE = 100

print("PI:", PI)
print("MAX_SIZE:", MAX_SIZE)
