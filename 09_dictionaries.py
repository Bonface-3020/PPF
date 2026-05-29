# Dictionaries in Python
# Dictionaries are unordered, mutable collections of key-value pairs

# Creating a dictionary
person = {"name": "John", "age": 30, "city": "New York"}
print("Dictionary:", person)

# Accessing values by key
print("Name:", person["name"])
print("Age:", person["age"])

# Using get() method (safer, returns None if key doesn't exist)
print("Job:", person.get("job"))
print("Job with default:", person.get("job", "Not specified"))

# Adding new key-value pairs
person["job"] = "Engineer"
person["country"] = "USA"
print("After adding:", person)

# Modifying values
person["age"] = 31
print("After modification:", person)

# Removing key-value pairs
del person["country"]
print("After deletion:", person)

popped = person.pop("job")
print("Popped value:", popped)
print("Dictionary:", person)

# Dictionary methods
student = {"name": "Alice", "gpa": 3.8, "major": "Computer Science"}

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# Checking if key exists
if "name" in student:
    print("Name exists in dictionary")

# Iterating through dictionary
print("\nIterating:")
for key in student:
    print(f"{key}: {student[key]}")

# Iterating with items()
print("\nUsing items():")
for key, value in student.items():
    print(f"{key}: {value}")

# Copying dictionaries
original = {"a": 1, "b": 2}
copy = original.copy()
copy["c"] = 3
print("Original:", original)
print("Copy:", copy)

# Merging dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}
print("Merged:", merged)



