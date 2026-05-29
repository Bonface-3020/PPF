# Sets in Python
# Sets are unordered, mutable collections of unique items
# No duplicate values allowed

# Creating sets
numbers = {1, 2, 3, 4, 5}
print("Set:", numbers)

fruits = {"Apple", "Banana", "Cherry"}
print("Set of fruits:", fruits)

# Creating an empty set (note: {} creates dict, not set)
empty_set = set()
print("Empty set:", empty_set)

# Set from list (removes duplicates)
numbers_with_duplicates = [1, 2, 2, 3, 3, 3, 4]
unique_numbers = set(numbers_with_duplicates)
print("Unique numbers:", unique_numbers)

# Adding elements
numbers.add(6)
print("After add:", numbers)

# Removing elements
numbers.remove(1)
print("After remove:", numbers)

numbers.discard(10)  # Does not raise error if element doesn't exist
print("After discard:", numbers)

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# Union (all elements)
print("Union:", set1 | set2)
print("Union method:", set1.union(set2))

# Intersection (common elements)
print("Intersection:", set1 & set2)
print("Intersection method:", set1.intersection(set2))

# Difference (elements in first set but not in second)
print("Difference:", set1 - set2)
print("Difference method:", set1.difference(set2))

# Symmetric difference (elements in either set but not both)
print("Symmetric difference:", set1 ^ set2)

# Checking if subset or superset
small_set = {1, 2}
large_set = {1, 2, 3, 4}
print("Is {1, 2} subset of {1, 2, 3, 4}?", small_set.issubset(large_set))
print("Is {1, 2, 3, 4} superset of {1, 2}?", large_set.issuperset(small_set))

# Iterating through set
print("Set elements:")
for num in {10, 20, 30}:
    print("-", num)
