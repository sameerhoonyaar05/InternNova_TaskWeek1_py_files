# Task 7: Strings and Collections

# String operations
text = "I am learning Python"
print("--- String ---")
print("Original :", text)
print("upper()  :", text.upper())
print("lower()  :", text.lower())
print("replace():", text.replace("Python", "Data Analytics"))
print("find()   :", text.find("Python"))

# List operations
numbers = [40, 10, 30, 20]
print("\n--- List ---")
print("Original :", numbers)
numbers.append(50)
print("append() :", numbers)
numbers.remove(10)
print("remove() :", numbers)
numbers.sort()
print("sort()   :", numbers)

# Tuple creation and indexing
colors = ("red", "green", "blue")
print("\n--- Tuple ---")
print("Tuple         :", colors)
print("First element :", colors[0])
print("Last element  :", colors[-1])

# Dictionary of student information
student = {"name": "Sameer", "branch": "EC", "year": 3}
print("\n--- Dictionary ---")
for key, value in student.items():
    print(key, ":", value)

# Set operations
skills = {"Python", "Excel"}
print("\n--- Set ---")
print("Original :", sorted(skills))
skills.add("SQL")
print("add()    :", sorted(skills))
skills.remove("Excel")
print("remove() :", sorted(skills))
