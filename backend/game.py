def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)

SIZE = 3
EMPTY = ""

class InvalidMoveError(ValueError):
    """Raised when a move breaks the rules of the game."""


class TicTacToe:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [[EMPTY] * SIZE for _ in range(SIZE)]
        self.current_player = "X"
        self.status = "in_progress"   
        self.winner = None

    def make_move(self, row, col):
        if self.status != "in_progress":
            raise InvalidMoveError("Game is already over.")
        if not (_is_int(row) and _is_int(col)):
            raise InvalidMoveError("Row and column must be integers.")
        if not (0 <= row < SIZE and 0 <= col < SIZE):
            raise InvalidMoveError("Move is outside the board.")
        if self.board[row][col] != EMPTY:
            raise InvalidMoveError("Cell is already taken.")

        self.board[row][col] = self.current_player

        if self._has_won(self.current_player):
            self.status = "won"
            self.winner = self.current_player
        elif self._is_full():
            self.status = "draw"
        else:
            self.current_player = "O" if self.current_player == "X" else "X"

    def _has_won(self, player):
        rows = self.board
        cols = [[self.board[r][c] for r in range(SIZE)] for c in range(SIZE)]
        diagonals = [
            [self.board[i][i] for i in range(SIZE)],
            [self.board[i][SIZE - 1 - i] for i in range(SIZE)],
        ]
        return any(all(cell == player for cell in line)
                   for line in rows + cols + diagonals)

    def _is_full(self):
        return all(cell != EMPTY for row in self.board for cell in row)

    def to_dict(self):
        return {
            "board": self.board,
            "current_player": self.current_player,
            "status": self.status,
            "winner": self.winner,
        }