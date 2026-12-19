import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = [rock, paper, scissors]

user_choice = int(input("What do you choose? Type 1 for Rock, 2 for Paper, 3 for Scissors: "))
#1,2,3
if user_choice >= 0 and user_choice <= 2:
    print(game_images[user_choice])
computer_choice = random.randint(0,2)
#print(f"Computer chose {computer_choice}")
print("Computer chose")
print(game_images[computer_choice])

if user_choice >= 3 or user_choice < 0:
    print("You typed an invalid number. You Lose!")
if user_choice == 0 and computer_choice == 2:
    print("You wins!")
elif computer_choice ==0 and user_choice ==2:
    print("You lose!")
elif computer_choice > user_choice:
    print("You lose!")
elif user_choice >computer_choice:
    print("You win!")
elif computer_choice == user_choice:
    print("Its a draw!")
elif user_choice >= 3 or user_choice < 0:


# #else statement now never be printed because of instances we defined.(ex: i choose 435, comp. choose 2, so i win.
# else:
    print("You typed an invalid number. You Lose!")