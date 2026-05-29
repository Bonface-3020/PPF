# Logical Operators in Python
# Used to combine conditional statements: and, or, not

# AND operator - both conditions must be True
print("True and True:", True and True)
print("True and False:", True and False)
print("False and False:", False and False)

x = 10
print("5 < 10 and 10 < 15:", 5 < x and x < 15)

# OR operator - at least one condition must be True
print("True or True:", True or True)
print("True or False:", True or False)
print("False or False:", False or False)

y = 5
print("y < 0 or y > 10:", y < 0 or y > 10)
print("y < 0 or y > 3:", y < 0 or y > 3)

# NOT operator - reverses the boolean value
print("not True:", not True)
print("not False:", not False)

z = 20
print("not (z > 15):", not (z > 15))

# Practical examples
# Checking if user is eligible for discount
age = 65
is_student = False
eligible_for_discount = age >= 60 or is_student
print("Eligible for discount?", eligible_for_discount)

# Checking valid password
password = "SecurePass123"
is_long_enough = len(password) >= 8
has_uppercase = any(c.isupper() for c in password)
has_number = any(c.isdigit() for c in password)

valid_password = is_long_enough and has_uppercase and has_number
print("Valid password?", valid_password)

# Checking range with and
number = 50
in_range = number >= 0 and number <= 100
print(f"Is {number} in range 0-100?", in_range)

# Using not with conditions
is_logged_in = False
if not is_logged_in:
    print("Please log in first")

# Short-circuit evaluation
# If first condition is False, second is not evaluated
a = 5
b = 0
result = a > 0 and 10 / b  # Won't cause error because a > 0 is False
print("Short-circuit and works")

# Complex conditions
score = 85
attendance = 90
teacher_approval = True

can_graduate = (score >= 70 and attendance >= 80) and (teacher_approval or score >= 95)
print("Can graduate?", can_graduate)
