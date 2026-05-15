# Creating a list
fruits = ["apple", "banana", "cherry", "mango"]
print("Original List:", fruits)

# Accessing elements
print("First Fruit:", fruits[0])
print("Last Fruit:", fruits[-1])

# Modifying List
fruits[1] = "Blueberry"
print("After Modification:", fruits[1])

# Adding Elements
fruits.append("Green Apple") # Add at the end of the list
fruits.insert(1, "Red Banana") # insert at specific location
print("After Adding elements:", fruits)

# Remove elements
fruits.remove("Red Banana") # Remove by value
popped_item = fruits.pop() # Remove by last item
print("After Removing elements:", fruits)
print("Popped Item:", popped_item)

# List length
print("Number of Fruits:", len(fruits))

# Looping through the list
print("looping through the list")
for fruit in fruits:
    print(fruit)

# Looping through the index number
print("Looping through the list using the index number")
for i in range(len(fruits)):
    print(fruits[i])

# Looping using List comprehension
[print(x) for x in fruits]

# List Slicing
print("First Two fruits:", fruits[:2])

# Sorting List
fruits.sort()
print("After Sorting:", fruits)

# Reversing List
fruits.reverse()
print("After Reversing:", fruits)