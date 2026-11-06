
name = input("Enter your name: ")
age = int(input("Enter your age: "))

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

if num2 != 0:
    division = num1 / num2
else:
    division = "Cannot divide by zero"

print(f"Hello, {name}!")
print(f"Your age is {age}.")

print(f"Addition: {addition:g}")
print(f"Subtraction: {subtraction:g}")
print(f"Multiplication: {multiplication:g}")
print(f"Division: {division}")
