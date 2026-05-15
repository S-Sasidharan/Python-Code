# 1.Basic Function
import numbers


def greet():
    print("Hello World")
greet()

# 2. Function with parameters
def greet_user(name):
    print(f"Hello!, {name}")
greet_user("Alice")

# 3. Function with return value
def addition(a, b):
    return a + b

result = addition(2, 3)
print("Sum: ", result)

# 4. Function with default parameter
def power(base, exponent = 2):
    return base ** exponent

print("Square: ", power(2))
print("Cube: ", power(3, 3))

# 5. Function with keyword argument
def introduce(name, age):
    print(f"Hello, {name}, you are {age} years old")

introduce(age=50, name="Alice")

# 6. Arbitrary arguments (*args)
def sum_all(*num):
    return sum(num)

print("Total: ", sum_all(2, 3, 4, 5, 6))

# 7. Arbitrary Keyword arguments (*kwargs)
def display_info(**information):
    for key, value in information.items():
        print(f"{key}: {value}")

display_info(name="Alice", age=50, city="New York")

# 8. Lambda (anonymous function)
square = lambda x: x * x
print("Lambda Square: ", square(3))

# 9. Recursive function
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

print("Factorial value" ,factorial(5))