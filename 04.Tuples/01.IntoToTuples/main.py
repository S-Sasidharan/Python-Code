# Creating a tuple
from struct import unpack

my_tuple = (10, 20, 30, 40, 50)
print("Tuples: ", my_tuple)

# Accessing elements
print("First Element: ", my_tuple[0])
print("Last Element: ", my_tuple[-1])

# Slicing  a tuple
print("Sliced Tuple (1 - 3): ", my_tuple[1:4])

# Tuple with different Data type
mixed_tuple = (1, "Hello", 3.147, True)
print("Tuples: ", mixed_tuple)

# Nested Tuple
nested_Tuple = (1, 2, (3, 4, 5))
print("Tuples: ", nested_Tuple)
print("Accessing Nested Tuple: ", nested_Tuple[2][1])

# tuple Packing
packed = 100, 200, 300
print("Packed Tuples: ", packed)

# Unpacked Tuples
a, b, c = packed
print("Unpacked Value: ", a, b, c)

# Checking membership
print("Is 20 in Tuple?", 20 is my_tuple)

# Length of Tuple
print("Length of Tuple: ", len(my_tuple))

# Count and index number
print("Count of 20:", my_tuple.count(20))
print("Index of 30: ", my_tuple.index(30))

# attempting to modify
try:
    my_tuple[0] = 99
except TypeError as e:
    print("Error (Tuples are immutable):", e)