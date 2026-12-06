# ✊ Rock Paper Scissors

A simple command-line Rock Paper Scissors game built using Python as part of my hands-on Python learning journey.

This project explores how basic programming concepts can be combined to create an interactive game with random computer choices, user input, conditional logic, and repeated gameplay.

## 📌 Problem Statement

Develop a Python program that allows a user to play Rock Paper Scissors against the computer.

The program should:
- Display three choices: Rock, Paper, and Scissors.
- Accept the user's choice.
- Generate a random choice for the computer.
- Compare both choices and determine the winner.
- Handle invalid numerical choices.
- Allow the user to play multiple rounds until they decide to quit.

## 🎮 Game Rules

The winner is determined using the following rules:

| User Choice | Computer Choice | Result |
|---|---|---|
| Rock | Scissors | User Wins |
| Scissors | Paper | User Wins |
| Paper | Rock | User Wins |
| Same choices | Same choices | Draw |
| All other combinations | | Computer Wins |

## ✨ Features

- Interactive command-line gameplay.
- Random computer choices using Python's `random` module.
- Input validation for choices outside the accepted range.
- Automatic winner determination.
- Option to play multiple rounds.
- Simple and beginner-friendly implementation.

## 🛠️ Concepts Used

This project helped me practise the following Python concepts:

- **Variables:** Store user and computer choices.
- **Input and Output:** Accept user input and display game results.
- **Random Module:** Generate unpredictable computer choices using `random.randint()`.
- **While Loop:** Keep the game running for multiple rounds.
- **Conditional Statements:** Use `if`, `elif`, and `else` to determine the winner.
- **Logical Operators:** Combine conditions using `and` and `or`.
- **Input Validation:** Check whether the user's numerical choice is within the accepted range.
- **Break and Continue:** Control the execution of the game loop.

## ▶️ How to Run

**Prerequisites:**
- Python 3 installed on your system.
- A code editor or terminal.

**Steps:**

1. Clone or download this repository.
2. Navigate to the `rock-paper-scissors` folder.
3. Run the following command:

```bash
python solution.py
```

4. Enter your choice (1, 2, or 3).
5. Play against the computer and choose whether to continue.

## 💻 Sample Output

```text
===== ROCK PAPER SCISSORS =====
1. Rock
2. Paper
3. Scissors

Enter your choice (1-3): 1

Your choice: 1
Computer's choice: 3

You selected Rock
Computer selected Scissors

You Win!

Do you want to play again? (yes/no): yes

Enter your choice (1-3): 2

Your choice: 2
Computer's choice: 2

You selected Paper
Computer selected Paper

It's a Draw!

Do you want to play again? (yes/no): no

Thank you for playing!
```

## 📖 What I Learned

Through this project, I practised combining Python fundamentals to build an interactive program.

I gained experience in:
- Working with Python's random module.
- Applying conditional logic to implement game rules.
- Controlling program execution using loops.
- Validating user input.
- Breaking down a problem into logical steps and translating those steps into code.

## 🚀 Possible Improvements

Some enhancements I could explore in future versions:

- Handle non-numeric inputs without terminating the program.
- Maintain a scoreboard for the user and computer.
- Display the total number of rounds played.
- Improve the overall game interface.

---

**Learning by building. Improving one project at a time.** 🐍
