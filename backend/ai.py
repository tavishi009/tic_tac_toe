import pickle
import random
from pathlib import Path

with open(Path(__file__).parent / "q_table.pkl", "rb") as f:
    Q = pickle.load(f)

def legal_moves(game):
    return [(r, c) for r in range(3) for c in range(3) if game.board[r][c] == ""]

def get_state(game):
    return "".join(cell if cell else "." for row in game.board for cell in row)

def choose_move(game):
    state = get_state(game)
    moves = legal_moves(game)
    scores = [Q.get((state, m), 0.0) for m in moves]
    best = max(scores)
    return random.choice([m for m, s in zip(moves, scores) if s == best])