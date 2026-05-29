# Comparison Operators in Python
# Used to compare values and return True or False

# Equal to (==)
print("5 == 5:", 5 == 5)
print("5 == 3:", 5 == 3)

# Not equal to (!=)
print("5 != 3:", 5 != 3)
print("5 != 5:", 5 != 5)

# Greater than (>)
print("5 > 3:", 5 > 3)
print("3 > 5:", 3 > 5)

# Less than (<)
print("3 < 5:", 3 < 5)
print("5 < 3:", 5 < 3)

# Greater than or equal to (>=)
print("5 >= 5:", 5 >= 5)
print("5 >= 3:", 5 >= 3)
print("3 >= 5:", 3 >= 5)

# Less than or equal to (<=)
print("5 <= 5:", 5 <= 5)
print("3 <= 5:", 3 <= 5)
print("5 <= 3:", 5 <= 3)

# Comparing strings
print("'apple' == 'apple':", "apple" == "apple")
print("'apple' == 'Apple':", "apple" == "Apple")
print("'apple' < 'banana':", "apple" < "banana")

# Comparing different types
print("5 == 5.0:", 5 == 5.0)
print("'5' == 5:", '5' == 5)

# Chaining comparisons
x = 10
print("5 < 10 < 15:", 5 < x < 15)
print("1 < 2 < 1:", 1 < 2 < 1)

# Using comparisons in variables
age = 25
is_adult = age >= 18
print("Is adult?", is_adult)

# Using comparisons in conditions
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
else:
    print("Grade: C")

# Practical example
# Check if a number is within a range
number = 42
if 1 <= number <= 100:
    print(f"{number} is between 1 and 100")

# Checking list membership
fruits = ["apple", "banana", "cherry"]
favorite = "banana"
if favorite in fruits:
    print(f"{favorite} is in the list")
