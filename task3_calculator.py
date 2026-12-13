# Task 3: Calculator using Operators
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition       :", a + b)
print("Subtraction    :", a - b)
print("Multiplication :", a * b)

# Division and modulus by zero are not allowed
if b != 0:
    print("Division       :", a / b)
    print("Modulus        :", a % b)
else:
    print("Division and Modulus are not possible with zero")
