# The input() function
# Used to take input from the user

# Basic input
name = input("Enter your name: ")
print("Hello,", name)

# Input always returns a string
age_str = input("Enter your age: ")
print("Age:", age_str)
print("Type:", type(age_str))

# Taking input and converting to integer
age = int(input("Enter your age: "))
print("Your age:", age)

# Taking input and converting to float
height = float(input("Enter your height: "))
print("Your height:", height)

# Multiple inputs
first_name = input("First name: ")
last_name = input("Last name: ")
print("Full name:", first_name, last_name)

# Input with default value simulation
user_input = input("Enter something (or press Enter): ")
if user_input == "":
    print("You entered nothing")
else:
    print("You entered:", user_input)
