import random
playing = True
number = str(random.randint(10,20))

print("you have to guess a number from 1 to 20")
print("the game ends when you get one hero!")

while playing:
    guess = input("Guess a number between 10 and 20: ")
    if guess == number:
        print("that was correct!")
        print("the number was: ",number)
        break
    else:
        print("that guess was wrong, try again")
