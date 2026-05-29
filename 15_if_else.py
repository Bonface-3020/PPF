# If-Else Statements in Python
# Used to make decisions based on conditions

# Simple if statement
age = 18
if age >= 18:
    print("You are an adult")

# If-else statement
temperature = 20
if temperature > 30:
    print("It's hot outside")
else:
    print("It's not too hot")

# If-elif-else statement
score = 75
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
print(f"Grade: {grade}")

# Multiple conditions with and
username = "john"
password = "secure123"
if username == "john" and password == "secure123":
    print("Login successful")
else:
    print("Invalid credentials")

# Multiple conditions with or
day = "Saturday"
is_holiday = False
if day == "Saturday" or day == "Sunday" or is_holiday:
    print("It's a day off!")
else:
    print("It's a work day")

# Nested if statements
x = 10
y = 5
if x > 0:
    if y > 0:
        print("Both x and y are positive")
    else:
        print("x is positive, y is not")
else:
    print("x is not positive")

# If-else in one line (ternary operator)
age = 25
status = "adult" if age >= 18 else "minor"
print(f"Status: {status}")

# Checking string values
user_input = "yes"
if user_input.lower() == "yes":
    print("You said yes")

# Checking list membership
favorite_colors = ["blue", "green", "red"]
chosen_color = "blue"
if chosen_color in favorite_colors:
    print(f"{chosen_color} is a favorite color")

# Checking empty/non-empty
items = []
if items:
    print(f"You have {len(items)} items")
else:
    print("No items in list")

# Practical example: Calculate parking fee
hours = 3
if hours <= 1:
    fee = 2
elif hours <= 3:
    fee = 2 + (hours - 1) * 0.5
else:
    fee = 2 + 2 * 0.5 + (hours - 3) * 0.25

print(f"Parking fee for {hours} hours: ${fee:.2f}")
