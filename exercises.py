# Exercise 1 - Name and Age
name = input("Enter your name: ")
age = int(input("Enter your age: "))
yours_left = 30 - age
print(f"Hello {name}, you will turn 30 in {yours_left} years.")

# Exercise 2 - calculator
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("sum:", num1 + num2)
print("difference:", num1 - num2)
print("product:", num1 * num2)
print("division:", num1 / num2)

# Exercise 3 - Even or odd
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# Exercise 4 - Loops
for i in range(1, 11):
    print(i)
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# Exercise 5 - List
numbers = []
for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)
print("Highest:", max(numbers))
print("Lowest:", min(numbers))
