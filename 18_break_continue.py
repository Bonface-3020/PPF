# Break and Continue Statements
# break: Exits the loop immediately
# continue: Skips the rest of the current iteration

# BREAK - Exit loop early
print("Example 1: Break statement")
for i in range(1, 6):
    if i == 3:
        print("Breaking at 3")
        break
    print(i)

# Practical use of break: Search
print("\nExample 2: Search for item:")
shopping_list = ["milk", "eggs", "butter", "cheese", "bread"]
search_item = "butter"
for item in shopping_list:
    if item == search_item:
        print(f"Found {search_item}!")
        break
    print(f"Checking {item}...")

# Break in nested loops (breaks innermost only)
print("\nExample 3: Break in nested loops:")
for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            break
        print(f"({i},{j})", end=" ")
    print()

# Break in while loop
print("\nExample 4: Break in while loop:")
count = 0
while True:
    print(f"Count: {count}")
    count += 1
    if count >= 3:
        print("Breaking out")
        break

# CONTINUE - Skip to next iteration
print("\nExample 5: Continue statement:")
for i in range(1, 6):
    if i == 3:
        print("Skipping 3")
        continue
    print(i)

# Practical use of continue: Skip invalid items
print("\nExample 6: Skip invalid items:")
numbers = [1, 2, -3, 4, -5, 6]
print("Positive numbers only:")
for num in numbers:
    if num < 0:
        continue
    print(num)

# Continue with string
print("\nExample 7: Skip vowels:")
word = "python"
for char in word:
    if char in "aeiouAEIOU":
        continue
    print(char)

# Difference between break and continue
print("\nExample 8: Break vs Continue:")
print("With break:")
for i in range(5):
    if i == 2:
        break
    print(i, end=" ")
print()

print("With continue:")
for i in range(5):
    if i == 2:
        continue
    print(i, end=" ")
print()

# Practical example: Process data, skip errors
print("\nExample 9: Data processing:")
data = [10, 20, "invalid", 30, 0, 40]
total = 0
for item in data:
    if item == "invalid":
        print("Skipping invalid item")
        continue
    if item == 0:
        print("Found zero, stopping")
        break
    total += item
    print(f"Added {item}, total: {total}")

# Continue in nested loops
print("\nExample 10: Continue in nested loops:")
for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            continue
        print(f"({i},{j})", end=" ")
    print()
