# Arithmetic Operators in Python
# Used to perform mathematical operations

# Addition
a = 10
b = 3
print("Addition:", a + b)

# Subtraction
print("Subtraction:", a - b)

# Multiplication
print("Multiplication:", a * b)

# Division (returns float)
print("Division:", a / b)

# Floor Division (returns integer, rounded down)
print("Floor Division:", a // b)

# Modulus (remainder)
print("Modulus:", a % b)

# Exponentiation (power)
print("Exponentiation:", a ** b)

# Order of operations (PEMDAS)
# Parentheses, Exponents, Multiplication, Division, Addition, Subtraction
result = 2 + 3 * 4
print("2 + 3 * 4 =", result)  # 14 (not 20)

result_with_parentheses = (2 + 3) * 4
print("(2 + 3) * 4 =", result_with_parentheses)  # 20

# Compound assignment operators
x = 10
x += 5  # Same as x = x + 5
print("x += 5:", x)

x -= 3  # Same as x = x - 3
print("x -= 3:", x)

x *= 2  # Same as x = x * 2
print("x *= 2:", x)

x /= 4  # Same as x = x / 4
print("x /= 4:", x)

x //= 2  # Same as x = x // 2
print("x //= 2:", x)

x %= 5  # Same as x = x % 5
print("x %= 5:", x)

x **= 2  # Same as x = x ** 2
print("x **= 2:", x)

# Practical examples
# Calculate area of circle
import math
radius = 5
area = math.pi * radius ** 2
print(f"Area of circle with radius {radius}: {area:.2f}")

# Calculate total cost
unit_price = 19.99
quantity = 3
total = unit_price * quantity
print(f"Total cost: ${total:.2f}")
