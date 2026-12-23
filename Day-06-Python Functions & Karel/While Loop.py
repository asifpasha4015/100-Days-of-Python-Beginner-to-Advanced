
# 1
print("\n1.WHILE LOOP")

count = 1

while count <= 5:
    print(count)
    count += 1


# 2. While loop with decrement
print("\n2. DECREMENT WHILE LOOP")

number = 5

while number >= 1:
    print(number)
    number -= 1


# 3. While loop with user input
print("\n3. USER INPUT WHILE LOOP")

password = ""

while password != "python123":
    password = input("Enter password: ")

print("Correct password!")


# 4. Infinite loop with break
print("\n4. WHILE TRUE WITH BREAK")

while True:
    user_input = input("Type 'exit' to stop: ")

    if user_input == "exit":
        break

    print("You entered:", user_input)


# 5. While loop with continue
print("\n5. WHILE LOOP WITH CONTINUE")

num = 0

while num < 10:
    num += 1

    if num == 5:
        continue

    print(num)


# 6. While loop with else
print("\n6. WHILE LOOP WITH ELSE")

x = 1

while x <= 5:
    print(x)
    x += 1
else:
    print("Loop completed!")


# 7. Nested while loop
print("\n7. NESTED WHILE LOOP")

i = 1

while i <= 3:
    j = 1

    while j <= 3:
        print(i, j)
        j += 1

    i += 1


# 8. While loop with condition
print("\n8. EVEN NUMBERS")

n = 2

while n <= 20:
    print(n)
    n += 2


# 9. While loop with list
print("\n9. WHILE LOOP WITH LIST")

fruits = ["Apple", "Banana", "Mango", "Orange"]

index = 0

while index < len(fruits):
    print(fruits[index])
    index += 1


# 10. While loop with break and else
print("\n10. BREAK AND ELSE")

a = 1

while a <= 5:
    if a == 3:
        print("Stopping at 3")
        break

    print(a)
    a += 1
else:
    print("Loop completed without break")

print("\nALL WHILE LOOP EXAMPLES COMPLETED!")
