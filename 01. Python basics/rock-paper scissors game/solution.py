import random

print("===== ROCK PAPER SCISSORS =====")
print("1. Rock")
print("2. Paper")
print("3. Scissors")

while True:

    user = int(input("\nEnter your choice (1-3): "))

    # Validate user input
    if user < 1 or user > 3:
        print("Invalid choice! Enter a number between 1 and 3.")
        continue

    # Generate computer choice
    computer = random.randint(1, 3)

    print("Your choice:", user)
    print("Computer's choice:", computer)

    # Display choices
    if user == 1:
        print("You selected Rock")
    elif user == 2:
        print("You selected Paper")
    else:
        print("You selected Scissors")

    if computer == 1:
        print("Computer selected Rock")
    elif computer == 2:
        print("Computer selected Paper")
    else:
        print("Computer selected Scissors")

    # Determine the winner
    if user == computer:
        print("It's a Draw!")

    elif (user == 1 and computer == 3) or (user == 2 and computer == 1) or (user == 3 and computer == 2):
        print("You Win!")

    else:
        print("Computer Wins!")

    # Play again
    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("Thank you for playing!")
        break
        
