import random

options = ['rock', 'paper', 'scissors']

user_choice = input("enter rock, paper or scissors:")

computer_choice = (random.choice(options))

print("the computer chose: ", computer_choice)
if user_choice == computer_choice:
    print("its a tie")
elif user_choice == 'rock' and computer_choice == 'scissors':
    print("you win!")

elif user_choice == 'scissors' and computer_choice == 'paper':
    print("you win!")

elif user_choice == 'paper' and computer_choice == 'rock':
    print("you win!")

else:
    print("you lose!")
