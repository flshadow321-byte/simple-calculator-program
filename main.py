# Simple calculator program
# Made by ShadowTheProgrammer

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
operation = input("Enter the operation (+, -, *, /): ")

if operation == "+":
    print(f"The answer is: {num1 + num2}")
elif operation == "-":
    print(f"The answer is: {num1 - num2}")
elif operation == "*":
    print(f"The answer is: {num1 * num2}")
elif operation == "/":
    print(f"The answer is: {num1 / num2}")
else:
    print("Invalid operation. Please enter a valid operation.")
