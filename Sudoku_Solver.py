class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:

        def isValid(row, col, num):

            for i in range(9):

                # Check row
                if board[row][i] == num:
                    return False

                # Check column
                if board[i][col] == num:
                    return False

                # Check 3x3 sub-box
                box_row = 3 * (row // 3) + i // 3
                box_col = 3 * (col // 3) + i % 3

                if board[box_row][box_col] == num:
                    return False

            return True

        def solve():

            for row in range(9):
                for col in range(9):

                    if board[row][col] == ".":

                        for num in "123456789":

                            if isValid(row, col, num):

                                board[row][col] = num

                                if solve():
                                    return True

                                # Backtrack
                                board[row][col] = "."

                        return False

            return True

        solve()


# Create Solution object
obj = Solution()

# Input Sudoku board
board = [
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]

# Print original board
print("Input Sudoku Board:")

for row in board:
    print(" ".join(row))

# Solve Sudoku
obj.solveSudoku(board)

# Print solved board
print("\nSolved Sudoku Board:")

for row in board:
    print(" ".join(row))