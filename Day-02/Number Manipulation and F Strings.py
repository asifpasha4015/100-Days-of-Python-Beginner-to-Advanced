
# Day 2 - Number Manipulation and F-Strings in Python
# 100 Days of Code - Angela Yu


# 1. Rounding Numbers

print(round(8 / 3))

# Round to 2 decimal places
print(round(8 / 3, 2))

# Round to 3 decimal places
print(round(8 / 3, 3))


# 2. Floor Division

print(8 // 3)

# Difference between normal division and floor division
print(8 / 3)
print(8 // 3)


# 3. Number Manipulation

result = 4 / 2

result /= 2

print(result)


# 4. Incrementing a Variable

score = 0

score += 1

print(score)


# Other assignment operators

score = 10

score -= 2
print(score)

score *= 2
print(score)

score /= 2
print(score)


# 5. F-Strings

score = 0
height = 1.8
is_winning = True

print(f"Your score is = {score}")
print(f"Your height is = {height}")
print(f"Are you winning? {is_winning}")


# 6. F-Strings with Calculations

age = 20

print(f"I am {age} years old.")

print(f"In 5 years, I will be {age + 5} years old.")


# 7. F-Strings with Multiple Variables

name = "Angela"
score = 100
height = 1.65

print(f"My name is {name}.")
print(f"My score is {score}.")
print(f"My height is {height} metres.")
