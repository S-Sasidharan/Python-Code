# 1. Basic List comprehension
# Create a list of squares from 1 to 10
Squares = [x**2 for x in range(1,11)]
print("Squared:", Squares)

# 2. List Comprehension with filtering
# Get even number
even_numbers = [x for x in range(1,11) if x % 2 == 0]
print("Even numbers:", even_numbers)

# 3. List comprehension with if-else condition
condition = ["even" if x % 2 == 0 else "odd" for x in range(1,11) ]
print("Condition:", condition)

# 4. Nested List Comprehension
# Creating multiplication table
multiplication = [[i * j for i in range(1,11)] for j in range(1,11)]
print("Multiplication:", multiplication)

# 5. Flattening a nested list
nested = [[1,2], [3,4], [5,6]]
flattened = [item for sublist in nested for item in sublist]
print("Flattened:", flattened)

# 6. Applying function to elements
words = ["apple", "banana", "cherry"]
upper_word = [word.upper() for word in words]
print("Uppercase word:", upper_word)

# 7. using multiple condition
# Number is divisible by 2 & 3
divisible = [x for x in range(1,55) if x % 2 == 0 and x % 3 == 0]
print("Divisible word:", divisible)

# 8. List Comprehension with function call
def squared(x):
    return  x * x

result = [squared(x) for x in range(1,11)]
print("Result:", result)

# 9. Creating a list of tuples
pairs = [(x, x**2) for x in range(1,11)]
print("Number of square Pairs:", pairs)

# 10. Conditional transformation
nums = [5, -2, -1, 7, 0]
modified = [x if x >= 0 else 0 for x in nums ]
print("Modified:", modified)