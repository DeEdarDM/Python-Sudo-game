# Simple Sudoku Game in Python

def print_board(board):
    """Print the Sudoku board"""
    for i in range(len(board)):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - - - -")
        for j in range(len(board[0])):
            if j % 3 == 0 and j != 0:
                print(" | ", end="")
            if j == 8:
                print(board[i][j])
            else:
                print(str(board[i][j]) + " ", end="")

def find_empty(board):
    """Find an empty spot in the board (0 means empty)"""
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == 0:
                return (i, j)  # row, col
    return None

def valid(board, num, pos):
    """Check if placing num at pos is valid"""
    row, col = pos

    # Check row
    for j in range(len(board[0])):
        if board[row][j] == num and col != j:
            return False

    # Check column
    for i in range(len(board)):
        if board[i][col] == num and row != i:
            return False

    # Check 3x3 box
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True

def is_full(board):
    """Check if the board is completely filled"""
    return find_empty(board) is None

def play_game(board):
    """Main game loop"""

    print("\n🎮 Welcome to the Sudoku Number Puzzle Game!")
    print("Instructions:")
    print("- Empty spaces are shown as 0.")
    print("- Enter row (0-8), column (0-8), and a number (1-9).")
    print("- The game will check if your move is valid.")
    print("- Keep playing until you solve the puzzle.\n")

    while not is_full(board):
        print_board(board)
        row = int(input("Enter row (0-8): "))
        col = int(input("Enter col (0-8): "))
        num = int(input("Enter number (1-9): "))

        if valid(board, num, (row, col)):
            board[row][col] = num
        else:
            print("❌ Invalid move! Try again.")

    print("\n🎉 Congratulations! You solved the Sudoku! 🎉")
    print_board(board)


# Example Sudoku puzzle (0 = empty)
sudoku_board = [
    [7, 8, 0, 4, 0, 0, 1, 2, 0],
    [6, 0, 0, 0, 7, 5, 0, 0, 9],
    [0, 0, 0, 6, 0, 1, 0, 7, 8],
    [0, 0, 7, 0, 4, 0, 2, 6, 0],
    [0, 0, 1, 0, 5, 0, 9, 3, 0],
    [9, 0, 4, 0, 6, 0, 0, 0, 5],
    [0, 7, 0, 3, 0, 0, 0, 1, 2],
    [1, 2, 0, 0, 0, 7, 4, 0, 0],
    [0, 4, 9, 2, 0, 6, 0, 0, 7]
]

play_game(sudoku_board)
