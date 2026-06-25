# 1. Declare and initialize five variables with different data types

num = 10                  # Integer
price = 99.99             # Float
name = "Yamini"           # String
is_student = True         # Boolean
subjects = ["Python", "SQL", "DBMS"]   # List

print("Integer:", num)
print("Float:", price)
print("String:", name)
print("Boolean:", is_student)
print("List:", subjects)


# 2. Function to swap two variables

def swap_values(a, b):
    return b, a

x = 5
y = 15

x, y = swap_values(x, y)
print("\nAfter swapping:")
print("x =", x)
print("y =", y)


# 3. Simple calculator using user input

num1 = float(input("\nEnter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Division by zero is not allowed"
else:
    result = "Invalid operator"

print("Result:", result)


# 4. Variable scope using nested functions

def outer_function():
    count = 10

    def inner_function():
        nonlocal count
        count += 5
        print("Inside inner function:", count)

    inner_function()
    print("Inside outer function:", count)

outer_function()


# 5. Formatted string using user information

user_name = input("\nEnter your name: ")
user_age = input("Enter your age: ")
user_location = input("Enter your location: ")

message = f"My name is {user_name}, I am {user_age} years old, and I live in {user_location}."

print(message)