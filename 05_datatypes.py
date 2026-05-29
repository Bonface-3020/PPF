# Data Types in Python
# Common data types: int, float, str, bool, list, tuple, dict, set

# Integer (whole numbers)
num_int = 42
print("Integer:", num_int, "Type:", type(num_int))

# Float (decimal numbers)
num_float = 3.14
print("Float:", num_float, "Type:", type(num_float))

# String (text)
text = "Hello, Python!"
print("String:", text, "Type:", type(text))

# Boolean (True or False)
is_valid = True
is_complete = False
print("Boolean:", is_valid, "Type:", type(is_valid))

# List (ordered, mutable collection)
fruits = ["Apple", "Banana", "Cherry"]
print("List:", fruits, "Type:", type(fruits))

# Tuple (ordered, immutable collection)
colors = ("Red", "Green", "Blue")
print("Tuple:", colors, "Type:", type(colors))

# Dictionary (key-value pairs)
person = {"name": "John", "age": 30, "city": "New York"}
print("Dictionary:", person, "Type:", type(person))

# Set (unordered, unique items)
numbers = {1, 2, 3, 4, 5}
print("Set:", numbers, "Type:", type(numbers))

# Type casting
str_number = "123"
int_number = int(str_number)
print("String to Int:", int_number)

float_number = float("3.14")
print("String to Float:", float_number)

bool_value = bool(1)
print("1 to Bool:", bool_value)
