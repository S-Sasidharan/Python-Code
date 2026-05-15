# Basic Assignment
x = 10
name = "Python"

# Multiple Assignment (Same Value)
a = b= c = 10

# Multiple Assignment (Different Value)
a = b= c = 10, 9, 8

# Swapping Variable
a = 2
b = 5

a, b = b, a

# Unpacking (Sequence Assignment)
nums = [1,2,3]
a, b, c = nums

# Extended Unpacking (Capturing Multiple values)
a, *b = [1, 2, 3, 4]

*a, b = [1, 2, 3, 4]

# Chained Assignment with Expressions
x = y = 10 + 5

# Assignment Expression (Walrus operator :=)
if(n := len([1,2,3])) > 2:
    print(n)

# Type Annotated Operator
age: int  = 24
name: str = "Anna"

# Dynamic Typing
x = 5
x = "Bob"