def can_place_in_row(board, row, number):
    """Checks if a number can be placed in a row."""
    return number not in board[row]


def can_place_in_column(board, column, number):
    """Checks if a number can be placed in a column."""
    return number not in [
        board[i][column] for i in range(9)
    ]


def can_place_in_box(board, row, column, number):
    """Checks if a number can be placed in a 3x3 box."""

    box_row = (row // 3) * 3
    box_column = (column // 3) * 3

    for i in range(box_row, box_row + 3):
        for j in range(box_column, box_column + 3):

            if board[i][j] == number:
                return False

    return True


def is_valid_move(board, row, column, number):
    """Checks whether a move is valid."""

    if not (0 <= row < 9 and 0 <= column < 9):
        return False

    return (
        1 <= number <= 9
        and board[row][column] == 0
        and can_place_in_row(board, row, number)
        and can_place_in_column(board, column, number)
        and can_place_in_box(board, row, column, number)
    )


def get_candidates(board, row, column):
    """Returns all valid numbers for an empty cell."""

    if not (0 <= row < 9 and 0 <= column < 9):
        return []

    if board[row][column] != 0:
        return []

    candidates = []

    for number in range(1, 10):

        if is_valid_move(board, row, column, number):
            candidates.append(number)

    return candidates
