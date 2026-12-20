# Amarnath Pohanerkar
# Date - 11-14-2026
# Check whether a 9x9 Sudoku board (NumPy array) is valid.

# Importing NumPy libraries.
import numpy as np


# function to see whether Sudoku is valid.
def is_valid_sudoku(board):

    board = np.asarray(board)

    # Shape check
    if board.shape != (9, 9):
        return False

    # Value check: only integers 0-9 allowed
    if not np.issubdtype(board.dtype, np.integer):
        return False
    if board.min() < 0 or board.max() > 9:
        return False

    def has_no_duplicates(group):
        # True if the non-zero values in `group` are all unique.
        values = group[group != 0]
        return len(values) == len(np.unique(values))

    # Check each row and column
    for i in range(9):
        if not has_no_duplicates(board[i, :]):   # row i
            return False
        if not has_no_duplicates(board[:, i]):   # column i
            return False

    # Check each 3x3 box
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            box = board[r:r + 3, c:c + 3].flatten()
            if not has_no_duplicates(box):
                return False

    return True


# function to return True if the board is valid AND completely filled.
def is_solved(board):
    board = np.asarray(board)
    return is_valid_sudoku(board) and bool(np.all(board != 0))



# A valid, completely solved board
valid_board = np.array([
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ])

# Partially filled but valid board (0 = empty)
partial_board = np.array([
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ])

# Invalid: duplicate 5 in the first row
bad_row = valid_board.copy()
bad_row[0, 1] = 5

# Invalid: duplicate in a column (two 6s in column 0)
bad_col = partial_board.copy()
bad_col[2, 0] = 6

# Invalid: duplicate in a 3x3 box (two 9s in top-middle box)
bad_box = np.zeros((9, 9), dtype=int)
bad_box[0, 3] = 9
bad_box[2, 5] = 9

# Invalid: wrong shape
bad_shape = np.zeros((8, 9), dtype=int)

tests = [
        ("Valid solved board", valid_board),
        ("Valid partial board", partial_board),
        ("Duplicate in row", bad_row),
        ("Duplicate in column", bad_col),
        ("Duplicate in 3x3 box", bad_box),
        ("Wrong shape (8x9)", bad_shape),
    ]

for name, board in tests:
    print(f"{name}: valid = {is_valid_sudoku(board)}")

print("\nValid solved board is complete:", is_solved(valid_board))
print("Valid partial board is complete:", is_solved(partial_board))


