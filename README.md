# Number Guessing Game

A simple command-line number guessing game built in Python, made as a practice project while learning core Python fundamentals as a first-year Software Engineering student.

## About

The program picks a random number, and the player has to guess it within a limited number of attempts. After each wrong guess, the game tells you if your guess was too high or too low, and how many attempts you have left. Once the game ends (win or lose), you can choose to play again.

This was built as a follow-up to a basic calculator project, with the goal of practicing loops, functions, and input handling in a slightly more interactive program.

## Features

- Three difficulty levels (easy, medium, hard) — changes both the number range and the number of attempts given
- Input validation — rejects non-numeric input and invalid menu choices instead of crashing
- Tracks and displays remaining attempts after each guess
- Replay option after each game, without restarting the program
- Reveals the correct number if the player runs out of attempts

## How to run

Requires Python 3.

```bash
python number_guessing_game.py
```

Follow the on-screen prompts to choose a difficulty and start guessing.

## What I learned / practiced

- Using `while` loops with `break` to control when a loop should end
- Writing functions and passing values between them as parameters, instead of relying on variables defined outside the function (this caused a few scoping bugs while building it, which was a good lesson in itself)
- Basic input validation using `try`/`except`
- Structuring a small program into multiple functions instead of one long script
- Using f-strings to build dynamic messages

## Tech used

- Python 3 (standard library only — `random` module)

## Status

This is a learning project, not a polished product. Feedback and suggestions are welcome.