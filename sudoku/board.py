def create_board():
    """Creates an empty Sudoku board."""
    board = [[0] * 9 for _ in range(9)]
    return board


def display_board(board):
    """Displays the Sudoku board in a readable format."""

    for row in range(9):

        if row % 3 == 0 and row != 0:
            print("-" * 25)

        for column in range(9):

            if column % 3 == 0 and column != 0:
                print("|", end=" ")

            number = board[row][column]

            if number == 0:
                print(".", end=" ")
            else:
                print(number, end=" ")

        print()


def reset_board():
    """Returns a new empty Sudoku board."""
    return create_board()
