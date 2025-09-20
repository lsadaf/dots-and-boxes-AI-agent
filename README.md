# Dots and Boxes AI

This project implements a simple AI for the classic game **Dots and Boxes**.

## How it works
- The game is played on a grid of dots.
- Players take turns drawing lines between adjacent dots.
- If a player completes the fourth side of a square, they capture that box.

## AI
- The `Ai` class chooses moves using a **minimax** search.
- It looks for moves that can complete a box or block the opponent.
- The `GameState` class stores the current state of the game.

## How to Use
1. Import the `Ai` class from `player.py`.
2. Create an AI object with a board size:  
   ```python
   from player import Ai
   ai = Ai((3, 3))  # 3x3 dots grid
   ```
3. Keep a list of moves (lines drawn).
4. Call `ai.decide(moves)` to get the AI’s next move.

## Example
```python
from player import Ai

shape = (3, 3)
ai = Ai(shape)
moves = []  # no moves yet

next_move = ai.decide(moves)
print("AI plays:", next_move)
```
