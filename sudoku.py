import random

def create_board():
    """Creates an empty Sudoku board."""
    board = [[0] * 9 for _ in range(9)]
    return board

def can_place_in_row(board, row, number):
    """Checks if a number can be placed in a specific row."""
    return number not in board[row]

def can_place_in_column(board, column, number):
    """Checks if a number can be placed in a specific column."""
    return number not in [board[i][column] for i in range(9)]

def can_place_in_box(board, row, column, number):
    """Checks if a number can be placed in a specific 3x3 box."""
    box_row = (row // 3) * 3
    box_column = (column // 3) * 3
    for i in range(box_row, box_row + 3):
        for j in range(box_column, box_column + 3):
            if board[i][j] == number:
                return False
    return True

def is_valid_move(board, row, column, number):
    """Checks if placing a number in a specific cell is valid."""
    return (1 <= number <= 9
            and board[row][column] == 0
            and can_place_in_row(board, row, number)
            and can_place_in_column(board, column, number)
            and can_place_in_box(board, row, column, number))

def get_candidates(board, row, column):
    """Returns a list of valid numbers that can be placed in a specific cell."""
    if board[row][column] != 0:
        return []
    
    candidates = []
    for number in range(1, 10):
        if is_valid_move(board, row, column, number):
            candidates.append(number)
    return candidates

def find_empty_cell(board):
    for row in range(9):
        for column in range(9):
            if board[row][column] == 0:
                return row, column

    return None