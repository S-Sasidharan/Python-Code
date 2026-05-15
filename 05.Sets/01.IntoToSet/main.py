# Creating sets
set_A = {1, 2, 3, 4}
set_B = {3, 4, 5, 6}

print("Set A:", set_A)
print("Set b:", set_B)

# Adding elements
set_A.add(7)
print("\nAfter adding 7 to Set A:", set_A)

# Removing elements
set_A.remove(2)
print("\nAfter removing 2 from Set A:", set_A)

# Union (all unique elements from both sets)
union_set = set_A | set_B
print("\nUnion set A and B:", union_set)

# Intersection
intersection_set = set_A & set_B
print("\nIntersection set A and B:", intersection_set)

# Difference (elements in either set But not both
difference_set = set_A - set_B
print("\nDifference (A - B):", difference_set)

# Symmetric Difference (elements in either set but not both)
symmetric_set = set_A ^ set_B
print("\nSymmetric difference:", symmetric_set)

# Checking membership
print("\nIs 3 in Set A?", 3 in set_A)

# Iterating through a set
print("\nIterating through Set B")
for item in set_B:
    print(item)

# Removing duplicated from a list using set
number = [1, 2, 2,3, 4, 4, 5]
unique_number = set(number)
print("\nOriginal number:", number)
print("\nUnique number:", unique_number)

# Frozen Set
x = frozenset({"a", "b", "c"})
print("Frozen set: ", x)
print(type(x))