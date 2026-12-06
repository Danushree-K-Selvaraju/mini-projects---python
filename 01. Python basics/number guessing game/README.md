# Number Guessing Game 🎯

A beginner-friendly Python game where the computer randomly selects a number between 1 and 100, and the player has 7 attempts to guess it correctly.

## Features

- Generates a random number between 1 and 100.
- Gives the player 7 attempts.
- Provides hints if the guess is too high or too low.
- Validates guesses to ensure they are within the specified range.
- Displays the correct number if the player runs out of attempts.

## Concepts Used

- `random` module
- Variables and user input
- `while` loop
- `if-elif-else` statements
- Input validation
- `break` statement
- Incrementing and decrementing counters

## How to Run

1. Make sure Python is installed.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the following command:

```bash
python solution.py
```

## Sample Output

```text
===== NUMBER GUESSING GAME =====
I have selected a number between 1 and 100.
You have 7 attempts to guess it.

Enter your guess: 30
Too Low! Try a higher number.

Enter your guess: 70
Too High! Try a lower number.

Enter your guess: 50
Congratulations! You guessed the correct number!
You guessed it in 3 attempts.
```

*Note: The sample output is illustrative. The random number changes every time the program runs.*

## Future Improvements

- Add difficulty levels.
- Add an option to play again.
- Track the player's score.
- Handle non-numeric inputs.

---

**Language:** Python 3

**Project Type:** Beginner Python Project
