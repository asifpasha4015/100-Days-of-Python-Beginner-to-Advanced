
# Day 2 - Type Error, Type Checking and Type Conversion
# 100 Days of Code - Angela Yu


# 1. Type Error

# Example:
# len(12345)

# This produces a TypeError because len() cannot
# calculate the length of an integer.

# print(len(12345))


# 2. Type Checking

print(type("Hello"))
print(type(123))
print(type(3.14))
print(type(True))


# 3. Type Conversion

# Converting Integer to String

name_of_the_user = input("Enter your name: ")
length_of_name = len(name_of_the_user)

print("Number of letters in your name: " + str(length_of_name))


# Converting String to Integer

a = "123"
print(type(a))

a = int(a)
print(type(a))

print(a + 5)


# Converting Integer to Float

number = 100
number = float(number)

print(number)
print(type(number))


# Converting Float to Integer

number = 99.99
number = int(number)

print(number)
print(type(number))


# 4. Mathematical Operations

print(3 + 5)
print(7 - 4)
print(3 * 2)
print(6 / 3)
print(2 ** 3)


# 5. BMI Calculator

height = input("Enter your height in m: ")
weight = input("Enter your weight in kg: ")

bmi = int(weight) / float(height) ** 2

print(bmi)
