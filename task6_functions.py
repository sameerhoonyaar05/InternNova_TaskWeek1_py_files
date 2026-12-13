# Task 6: Functions

def square(number):
    return number * number

def average(a, b, c):
    return (a + b + c) / 3

num = float(input("Enter a number to square: "))
print("Square:", square(num))

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))
print("Average:", round(average(x, y, z), 2))
