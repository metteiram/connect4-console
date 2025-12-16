from game.board import Board


def test_drop_piece_gravity():
    board = Board(rows=6, cols=7)
    row1, _ = board.drop_piece(0, "X")
    row2, _ = board.drop_piece(0, "O")

    assert row1 == 5
    assert row2 == 4


def test_horizontal_win():
    board = Board()
    for col in range(4):
        row, _ = board.drop_piece(col, "X")
    assert board.check_winner(row, 3)


def test_vertical_win():
    board = Board()
    for _ in range(4):
        row, col = board.drop_piece(0, "X")
    assert board.check_winner(row, col)


def test_diagonal_win():
    board = Board()
    board.drop_piece(0, "X")

    board.drop_piece(1, "O")
    board.drop_piece(1, "X")

    board.drop_piece(2, "O")
    board.drop_piece(2, "O")
    board.drop_piece(2, "X")

    board.drop_piece(3, "O")
    board.drop_piece(3, "O")
    board.drop_piece(3, "O")
    row, col = board.drop_piece(3, "X")

    assert board.check_winner(row, col)
