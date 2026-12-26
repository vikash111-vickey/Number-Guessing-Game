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
├── game.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.10 or above
- No external libraries required

## Run the Game

The main implementation can be run as a module:

```bash
python -m src.number_guessing_game
```

The standalone version can also be run directly:

```bash
python game.py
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
