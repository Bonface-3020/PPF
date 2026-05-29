# Tuples in Python
# Tuples are ordered, immutable collections of items
# Once created, they cannot be modified

# Creating tuples
colors = ("Red", "Green", "Blue")
print("Tuple:", colors)

# Single element tuple (note the comma)
single = ("Apple",)
print("Single element tuple:", single)

# Tuple without parentheses
mixed = 1, "Hello", 3.14
print("Tuple without parentheses:", mixed)

# Accessing tuple elements
print("First color:", colors[0])
print("Last color:", colors[-1])

# Tuple length
print("Length:", len(colors))

# Tuple slicing
print("First two colors:", colors[0:2])
print("From index 1 to end:", colors[1:])

# Iterating through tuple
print("Colors:")
for color in colors:
    print("-", color)

# Unpacking tuples
r, g, b = colors
print("Red:", r, "Green:", g, "Blue:", b)

# Tuple methods
numbers = (1, 2, 3, 2, 4, 2)
print("Count of 2:", numbers.count(2))
print("Index of 3:", numbers.index(3))

# Concatenating tuples
tuple1 = (1, 2)
tuple2 = (3, 4)
combined = tuple1 + tuple2
print("Combined:", combined)

# Repeating tuples
repeated = ("Hi",) * 3
print("Repeated:", repeated)

# Converting list to tuple
my_list = [1, 2, 3]
my_tuple = tuple(my_list)
print("List to Tuple:", my_tuple)
