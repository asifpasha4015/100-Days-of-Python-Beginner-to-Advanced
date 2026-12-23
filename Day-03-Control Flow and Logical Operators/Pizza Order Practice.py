
print("Welcome to Python Pizza Deliveries!")

size = input("What size pizza do you want? S, M, or L: ")

pepperoni = input("Do you want pepperoni? Y or N: ")

extra_cheese = input("Do you want extra cheese? Y or N: ")

bill = 0

# Calculate pizza price
if size == "S":
    bill += 15

elif size == "M":
    bill += 20

elif size == "L":
    bill += 25

else:
    print("Invalid pizza size!")

# Calculate pepperoni price
if pepperoni == "Y":

    if size == "S":
        bill += 2

    else:
        bill += 3

# Calculate extra cheese price
if extra_cheese == "Y":
    bill += 1

print(f"Your final bill is: ${bill}")
