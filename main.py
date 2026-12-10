# Import functions from board.py
from sudoku.board import create_board, display_board, reset_board

# Import functions from validation.py
from sudoku.validation import is_valid_move, get_candidates


def main():

    # Create an empty Sudoku board
    board = create_board()

    # Display the board
    print("WELCOME TO SUDOKU!")
    display_board(board)

    # Test whether a move is valid
    row = 0
    column = 0
    number = 5

    if is_valid_move(board, row, column, number):

        board[row][column] = number
        print("\nMove accepted!")

    else:
        print("\nInvalid move!")

    # Display updated board
    display_board(board)

    # Display candidates for another cell
    print("\nCandidates for cell (0, 1):")
    print(get_candidates(board, 0, 1))


if __name__ == "__main__":
    main()
