# Task 5: Loops

# 1. Numbers from 1 to 20 using for loop
print("Numbers from 1 to 20:")
for i in range(1, 21):
    print(i, end=" ")
print()

# 2. Multiplication table
num = int(input("\nEnter a number for its table: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# 3. Even numbers from 1 to 50 using while loop
print("\nEven numbers from 1 to 50:")
n = 2
while n <= 50:
    print(n, end=" ")
    n += 2
print()
