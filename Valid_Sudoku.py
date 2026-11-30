class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):

                num = board[r][c]

                # Ignore empty cells
                if num == ".":
                    continue

                # Calculate 3x3 box index
                box_index = (r // 3) * 3 + (c // 3)

                # Check for duplicate values
                if (num in rows[r] or
                    num in cols[c] or
                    num in boxes[box_index]):
                    return False

                # Store the current number
                rows[r].add(num)
                cols[c].add(num)
                boxes[box_index].add(num)

        return True


# Create Solution object
obj = Solution()

# Example 1: Valid Sudoku
board1 = [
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

print("Example 1")
print("Sudoku Board:")

for row in board1:
    print(" ".join(row))

print("Output:", obj.isValidSudoku(board1))


# Example 2: Invalid Sudoku
board2 = [
    ["8","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]

print("\nExample 2")
print("Sudoku Board:")

for row in board2:
    print(" ".join(row))

print("Output:", obj.isValidSudoku(board2))