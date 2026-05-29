# Type Conversion in Python
# Converting one data type to another

# String to Integer
str_num = "42"
int_num = int(str_num)
print(f"String '{str_num}' to integer: {int_num}")
print(f"Type: {type(int_num)}")

# String to Float
str_decimal = "3.14"
float_num = float(str_decimal)
print(f"String '{str_decimal}' to float: {float_num}")
print(f"Type: {type(float_num)}")

# Integer to String
num = 100
str_num = str(num)
print(f"Integer {num} to string: '{str_num}'")
print(f"Type: {type(str_num)}")

# Float to Integer
decimal = 7.9
int_num = int(decimal)
print(f"Float {decimal} to integer: {int_num}")

# Integer to Float
num = 10
float_num = float(num)
print(f"Integer {num} to float: {float_num}")

# String to List (split)
sentence = "Hello World Python"
words = sentence.split()
print(f"String to list: {words}")

# List to String (join)
words = ["Hello", "World", "Python"]
sentence = " ".join(words)
print(f"List to string: '{sentence}'")

# String to Boolean
print("String to boolean:")
print(f"bool('Hello'): {bool('Hello')}")  # True
print(f"bool(''): {bool('')}")  # False
print(f"bool('False'): {bool('False')}")  # True (non-empty string)

# Integer to Boolean
print("Integer to boolean:")
print(f"bool(1): {bool(1)}")  # True
print(f"bool(0): {bool(0)}")  # False
print(f"bool(-5): {bool(-5)}")  # True

# List to Tuple
my_list = [1, 2, 3, 4]
my_tuple = tuple(my_list)
print(f"List to tuple: {my_tuple}")

# Tuple to List
my_tuple = (1, 2, 3, 4)
my_list = list(my_tuple)
print(f"Tuple to list: {my_list}")

# String to Set
text = "hello"
char_set = set(text)
print(f"String to set: {char_set}")

# List to Set (remove duplicates)
numbers = [1, 2, 2, 3, 3, 3, 4]
unique = set(numbers)
print(f"List to set: {unique}")

# Conversion with error handling
print("\nError handling:")
try:
    num = int("abc")
except ValueError:
    print("Cannot convert 'abc' to integer")

try:
    num = int("10.5")
except ValueError:
    print("Cannot convert '10.5' directly to integer")
    num = int(float("10.5"))  # Convert to float first, then to integer
    print(f"Converted through float: {num}")

# Practical example: User input processing
print("\nPractical example - Age calculator:")
birth_year_str = input("Enter your birth year: ")
try:
    birth_year = int(birth_year_str)
    current_year = 2024
    age = current_year - birth_year
    print(f"You are {age} years old")
except ValueError:
    print("Invalid input. Please enter a valid year.")

# Practical example: Calculate average
print("\nCalculate average:")
numbers_str = input("Enter numbers separated by spaces: ")
numbers = [int(x) for x in numbers_str.split()]
average = sum(numbers) / len(numbers)
print(f"Average: {average:.2f}")

# Using ord() and chr() for character conversion
print("\nCharacter to ASCII and vice versa:")
char = 'A'
ascii_value = ord(char)
print(f"Character '{char}' has ASCII value: {ascii_value}")

ascii_code = 65
character = chr(ascii_code)
print(f"ASCII value {ascii_code} corresponds to character: '{character}'")
