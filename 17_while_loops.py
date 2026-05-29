# While Loops in Python
# Used to repeat code while a condition is True

# Basic while loop
count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1

# While loop with user input
print("\nGuessing game:")
secret = 7
guess = None
while guess != secret:
    guess = int(input("Guess a number between 1 and 10: "))
    if guess == secret:
        print("Correct! You guessed it!")
    elif guess < secret:
        print("Too low, try again")
    else:
        print("Too high, try again")

# While loop with break
print("\nLoop with break:")
number = 0
while True:  # Infinite loop, controlled by break
    print(f"Number: {number}")
    number += 1
    if number >= 3:
        break

# While loop with continue
print("\nSkip even numbers:")
x = 0
while x < 10:
    x += 1
    if x % 2 == 0:
        continue
    print(x)

# While loop with else
print("\nWhile-else:")
count = 0
while count < 3:
    print(f"Count: {count}")
    count += 1
else:
    print("Loop completed normally")

# Nested while loops
print("\nNested while loops:")
i = 1
while i <= 3:
    j = 1
    while j <= 3:
        print(f"{i},{j}", end=" ")
        j += 1
    print()
    i += 1

# Practical example: Input validation
print("\nInput validation:")
while True:
    age = input("Enter your age (must be 0-120): ")
    try:
        age = int(age)
        if 0 <= age <= 120:
            print(f"Valid age: {age}")
            break
        else:
            print("Age must be between 0 and 120")
    except ValueError:
        print("Please enter a valid number")

# Practical example: Calculate factorial
print("\nCalculate factorial:")
n = 5
factorial = 1
original_n = n
while n > 0:
    factorial *= n
    n -= 1
print(f"Factorial of {original_n}: {factorial}")

# Difference between while and for
print("\nComparison:")
print("For loop (when you know iterations):")
for i in range(3):
    print(i)

print("While loop (when condition is unknown):")
counter = 0
while counter < 3:
    print(counter)
    counter += 1
