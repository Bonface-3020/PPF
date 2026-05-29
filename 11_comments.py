# Comments in Python
# Comments are used to explain code and are ignored by the interpreter
# A single-line comment starts with #

# This is a comment
print("Hello, World!")  # This is an inline comment

# Comments can explain what the code does
age = 25  # Variable to store age

# It's good practice to write comments for complex logic
# Calculate the average of three numbers
num1 = 10
num2 = 20
num3 = 30
average = (num1 + num2 + num3) / 3
print("Average:", average)

# Multi-line comments can be done with multiple # symbols
# This is a multi-line comment
# that spans multiple lines
# for better readability

# Or using triple quotes (also used for docstrings)
"""
This is a multi-line comment using triple quotes.
It's often used for longer explanations.
Python will treat this as a string literal.
"""

# Comments should be clear and concise
counter = 0  # Initialize counter

# Bad comment (obvious what code does)
x = 5  # Assign 5 to x

# Good comment (explains why)
max_retries = 3  # Allow up to 3 retries for network requests

# Comments for complex calculations
# Using the quadratic formula: x = (-b ± √(b²-4ac)) / 2a
a = 1
b = -5
c = 6
discriminant = (b**2) - (4*a*c)
print("Discriminant:", discriminant)

# TODO: Add error handling
# NOTE: This calculation assumes positive numbers
# FIXME: Need to handle division by zero
print("Comments help other developers understand your code")
