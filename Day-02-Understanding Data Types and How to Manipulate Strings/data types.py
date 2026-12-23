
# Day 2 - Python Primitive Data Types
# 100 Days of Code - Angela Yu

# 1. String
print("Hello"[0])
print("Hello"[4])

print("123" + "345")


# 2. Integer
print(123 + 345)

# Large Integers
print(123_456_789)


# 3. Float
print(3.14159)


# 4. Boolean
print(True)
print(False)


# 5. Checking Data Types
print(type("Hello"))
print(type(123))
print(type(3.14))
print(type(True))


# 6. Type Error Example
# print("Number of letters in your name: " + len(input("Enter your name: ")))
# This causes a TypeError because len() returns an integer.

# 7. Type Checking and Type Conversion
name_of_the_user = input("Enter your name: ")
length_of_name = len(name_of_the_user)

print("Number of letters in your name: " + str(length_of_name))


# 8. Mathematical Operations
print(3 + 5)
print(7 - 4)
print(3 * 2)
print(6 / 3)
print(2 ** 3)


# 9. BMI Calculator
height = input("Enter your height in m: ")
weight = input("Enter your weight in kg: ")

bmi = int(weight) / float(height) ** 2

print(bmi)
