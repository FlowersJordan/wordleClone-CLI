# Wordle Clone

A command-line implementation of the popular word game Wordle, built in Python.

## Description

This is a Python-based clone of Wordle where players have 6 attempts to guess a randomly generated 5-letter word. After each guess, letters are color-coded to provide feedback:

- **Green**: Letter is correct and in the right position
- **Yellow**: Letter is in the word but in the wrong position
- **Gray**: Letter is not in the word

## Features

- Random 5-letter word generation using the wonderwords library
- Color-coded feedback using ANSI terminal colors
- Input validation to ensure valid 5-letter guesses
- Win/loss tracking with guess count
- 6 maximum guesses per game

## How to Run

1. Install the required package:
```
pip install wonderwords
```

2. Run the game:
```
python wordle.py
```

## How to Play

1. When prompted, enter a 5-letter word guess
2. View the color-coded feedback for your guess
3. Continue guessing based on the feedback
4. Win by guessing the correct word within 6 attempts

## What I Learned

- Working with string indexing and comparison
- Implementing game loop logic with multiple win/lose conditions
- Input validation and error handling
- Using ANSI color codes for terminal output
- Breaking down complex problems into smaller, manageable pieces