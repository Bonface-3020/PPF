# Strings in Python
# Strings are sequences of characters enclosed in quotes

# Creating strings
single_quote = 'Hello'
double_quote = "World"
multi_line = """This is a
multi-line
string"""

print(single_quote)
print(double_quote)
print(multi_line)

# String concatenation
first = "Hello"
second = "World"
result = first + " " + second
print(result)

# String repetition
print("Ha" * 3)

# String indexing (0-based)
text = "Python"
print("First character:", text[0])
print("Last character:", text[-1])
print("Second character:", text[1])

# String slicing
print("First 3 characters:", text[0:3])
print("From index 2 to end:", text[2:])
print("Every 2nd character:", text[::2])

# String methods
text = "hello world"
print("Uppercase:", text.upper())
print("Capitalize:", text.capitalize())
print("Replace:", text.replace("world", "python"))
print("Split:", text.split())
print("Length:", len(text))

# String formatting
name = "Alice"
age = 25
print(f"My name is {name} and I'm {age} years old")
print("My name is {} and I'm {} years old".format(name, age))
print("My name is %s and I'm %d years old" % (name, age))

# Checking if substring exists
if "world" in "hello world":
    print("'world' is in the string")
