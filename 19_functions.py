# Functions in Python
# Functions are reusable blocks of code

# Basic function
def greet():
    print("Hello, World!")

greet()  # Calling the function

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# Function with multiple parameters
def add(a, b):
    print(f"Sum of {a} and {b} is {a + b}")

add(5, 3)
add(10, 20)

# Function with return value
def multiply(a, b):
    return a * b

result = multiply(4, 5)
print(f"Result: {result}")

# Function with default parameters
def introduce(name, age=25):
    print(f"I am {name} and I'm {age} years old")

introduce("John")
introduce("Alice", 30)

# Function with multiple return values
def get_coordinates():
    x = 10
    y = 20
    return x, y

x_coord, y_coord = get_coordinates()
print(f"Coordinates: ({x_coord}, {y_coord})")

# Function with variable number of arguments
def sum_numbers(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print("Sum:", sum_numbers(1, 2, 3, 4, 5))

# Function with keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="John", age=30, city="New York")

# Docstring (documentation)
def calculate_area(radius):
    """Calculate the area of a circle.
    
    Args:
        radius: The radius of the circle
        
    Returns:
        The area of the circle
    """
    import math
    return math.pi * radius ** 2

print("Area:", calculate_area(5))

# Function with conditional logic
def check_age(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"

print(check_age(25))
print(check_age(15))

# Function calling another function
def square(x):
    return x ** 2

def sum_of_squares(a, b):
    return square(a) + square(b)

print("Sum of squares:", sum_of_squares(3, 4))

# Practical example: Calculator
def calculator(operation, a, b):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b if b != 0 else "Cannot divide by zero"

print("10 + 5 =", calculator("+", 10, 5))
print("10 - 5 =", calculator("-", 10, 5))
print("10 * 5 =", calculator("*", 10, 5))
print("10 / 5 =", calculator("/", 10, 5))

# Practical example: Grade calculator
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

scores = [95, 87, 72, 65, 55]
for score in scores:
    grade = get_grade(score)
    print(f"Score: {score}, Grade: {grade}")
