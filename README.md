<<<<<<< HEAD

# Number Guessing Game

An interactive Python command-line game where players guess a randomly generated secret number.

## Features

- Three difficulty levels: Easy, Medium, Hard.
- Random secret number generation.
- Too High and Too Low hints.
- Limited guessing attempts.
- Score calculation.
- Replay option.
- Input validation.
- Automated unit tests.

## Difficulty Levels

| Level | Number Range | Attempts |
|---|---|---|
| Easy | 1–50 | 10 |
| Medium | 1–100 | 7 |
| Hard | 1–200 | 5 |

## Project Structure

```text
12_Number_Guessing_Game/
├── src/
│   ├── __init__.py
│   └── number_guessing_game.py
├── tests/
│   └── test_number_guessing_game.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.10 or above
- No external libraries required

## Run the Game

```bash
python -m src.number_guessing_game
```

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Scoring System

Players earn 10 points for each unused attempt when they guess correctly.

For example, winning on the first attempt in Easy mode earns 100 points.

## Concepts Used

- Python classes and objects
- Random number generation
- Dictionaries
- Conditional statements
- Loops
- Exception handling
- Input validation
- Unit testing
=======
# Number Guessing Game

A command-line number guessing game built using Python.

## Features

- Random number generation
- Number between 1 and 100
- Maximum 7 attempts
- Hints: Too high / Too low
- Attempt counter
- Score calculation
- Game-over handling

## Technologies Used

- Python 3
- Random module
- While loop
- Conditional statements
- User input

## How to Run

Open the terminal and run:

```bash
python game.py
>>>>>>> origin/main
