# Creating a dictionary
student = {
    "Name": "Arun",
    "Age": 18,
    "Course": "Data Analysis"
}

print("Original Dictionary: ", student)

# Accessing values
print("\nName: ", student["Name"])
print("\nAge: ", student.get("Age"))

# Adding a new key-value pair
student["Grade"] = "A"
print("\nAfter Grade is added: ", student)

# Updating a value
student["Age"] = 21
print("\nAfter Age is update: ", student)

# Removing elements
student.pop("Course")
print("\nAfter pop is updated: ", student)

# Looping through dictionary
print("\nKeys:")
for key in student.keys():
    print(key)

print("\nValues:")
for value in student.values():
    print(value)

print("\nKey-Value pairs:")
for key, value in student.items():
    print(key, ":", value)

# Checking if a key exists
print("\nIs 'Name' in Dictionary? ", "Name" in student)

# Dictionary with nested data
students = {
    "StudentA": {
        "Name": "Arun",
        "Age": 18, },
    "StudentB": {
        "Name": "Bob",
        "Age": 16, }
}

print("\nNested Dictionary:")
for s_id, details in students.items():
    print(s_id, "->", details)

# using update() method
student.update({"city": "Chennai"})
print("\nAfter update(): ", student)