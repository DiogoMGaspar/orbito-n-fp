# Orbito N

A simple implementation of an "Orbito" board game where players attempt to complete lines of pieces on a rotating board. The only available implementation is in portuguese.

This was the second project made for the FP (Fundamentos da Programação / Programming Fundamentals) class at IST.


## Modes

### Easy

Attempts to play adjacent to its pieces.

### Normal

Leverages offense and defense, attempting to either increase its own sequence or block the player's.

### 2 Players

Alternating turns between 2 people.

## How to Play

Each position has a coordinate in the format "ColumnRow" (e.g., a5). Simply enter the coordinate you want to place a piece. The board will rotate clockwise after every turn. The first to complete a line wins.

You may edit the main function to fit your intended game settings.

## Run

To run the program:

```bash
python3 src/orbito_game.py
```

To run the tests:

Make sure you have pytest. You can install it system-wide or set up a virtual environment. For example:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
python3 -m pytest tests/public_tests.py
python3 -m pytest tests/private_tests.py
```