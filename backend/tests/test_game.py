import pytest
from game import TicTacToe, InvalidMoveError


@pytest.fixture
def g():
    return TicTacToe()


def play(game, moves):
    """Helper: play a list of (row, col) moves in order."""
    for r, c in moves:
        game.make_move(r, c)


def test_new_game_is_empty(g):
    assert g.board == [["", "", ""], ["", "", ""], ["", "", ""]]
    assert g.current_player == "X"
    assert g.status == "in_progress"
    assert g.winner is None


def test_players_alternate(g):
    g.make_move(0, 0)
    assert g.current_player == "O"
    g.make_move(1, 1)
    assert g.current_player == "X"


def test_move_places_symbol(g):
    g.make_move(1, 2)
    assert g.board[1][2] == "X"


def test_row_win(g):
    play(g, [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)])
    assert g.status == "won"
    assert g.winner == "X"


def test_column_win(g):
    play(g, [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)])
    assert g.status == "won"
    assert g.winner == "X"


def test_main_diagonal_win(g):
    play(g, [(0, 0), (0, 1), (1, 1), (0, 2), (2, 2)])
    assert g.winner == "X"


def test_anti_diagonal_win(g):
    play(g, [(0, 2), (0, 0), (1, 1), (0, 1), (2, 0)])
    assert g.winner == "X"


def test_o_can_win(g):
    play(g, [(0, 0), (1, 0), (0, 1), (1, 1), (2, 2), (1, 2)])
    assert g.winner == "O"


def test_draw(g):
    # X O X
    # X O O
    # O X X
    play(g, [(0, 0), (0, 1), (0, 2), (1, 1), (1, 0),
             (1, 2), (2, 1), (2, 0), (2, 2)])
    assert g.status == "draw"
    assert g.winner is None


def test_win_on_last_move_beats_draw(g):
    # X wins with the 9th move, which fills the board.
    # X O X
    # O O X
    # O X X  <- last X at (2,2) completes column 2? No: use a real case below.
    play(g, [(0, 0), (0, 1), (0, 2), (1, 0), (1, 2), (1, 1), (2, 1), (2, 0), (2, 2)])
    assert g.status == "won"
    assert g.winner == "X"


def test_cannot_play_taken_cell(g):
    g.make_move(0, 0)
    with pytest.raises(InvalidMoveError):
        g.make_move(0, 0)


@pytest.mark.parametrize("row,col", [(-1, 0), (0, -1), (3, 0), (0, 3), (5, 5)])
def test_out_of_range(g, row, col):
    with pytest.raises(InvalidMoveError):
        g.make_move(row, col)


def test_invalid_move_does_not_switch_player(g):
    g.make_move(0, 0)
    with pytest.raises(InvalidMoveError):
        g.make_move(0, 0)
    assert g.current_player == "O"


def test_no_moves_after_game_over(g):
    play(g, [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)])
    with pytest.raises(InvalidMoveError):
        g.make_move(2, 2)


def test_reset(g):
    g.make_move(0, 0)
    g.reset()
    assert g.board == [["", "", ""], ["", "", ""], ["", "", ""]]
    assert g.current_player == "X"

@pytest.mark.parametrize("row,col", [
    ("1", 0), (0, "1"), (None, 0), (0, None), (1.5, 0), (True, 0),
])
def test_non_integer_move_rejected(g, row, col):
    with pytest.raises(InvalidMoveError):
        g.make_move(row, col)
    assert g.board == [["", "", ""], ["", "", ""], ["", "", ""]]    