# Number guessing game

import random

number = random.randint(1,100)  # computer chooses one random number between 1 and 100

print("=====NUMBER GUESSING GAME=====")
print("I have selected a number between 1 and 100.")
print("You have 7 attempts to guess it.")

attempts = 0   

while attempts < 7:           #no of max attempts
    guess = int(input("Enter your guess :"))
    attempts += 1
    # comparing 
    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.")
        attempts = attempts - 1    
    elif guess > number :
        print("Too High!! Try a lower number.")
    elif guess < number:
        print("Too low!!!! Try a higher number.")
    elif guess == number:
        print("Congratss!!! You have guessd the correct number")
        print("You have guessed it in ", attempts, " attempts")
        break


# if they couldnt get it in 7 attempts

if attempts == 7 and guess != number:
    print("\nGame Over!")
    print("The correct number was:", number)
