# Validate a Sudoku board, then solve it using backtracking.
board = [
    list("530070000"),
    list("600195000"),
    list("098000060"),
    list("800060003"),
    list("400803001"),
    list("700020006"),
    list("060000280"),
    list("000419005"),
    list("000080079")
]
# Convert 0 to empty cells.
for r in range(9):
    for c in range(9):
        if board[r][c] == "0":
            board[r][c] = "."

def valid_board():
    for r in range(9):
        values = [x for x in board[r] if x != "."]
        if len(values) != len(set(values)):
            return False
    for c in range(9):
        values = [board[r][c] for r in range(9) if board[r][c] != "."]
        if len(values) != len(set(values)):
            return False
    for box_r in range(0, 9, 3):
        for box_c in range(0, 9, 3):
            values = []
            for r in range(box_r, box_r + 3):
                for c in range(box_c, box_c + 3):
                    if board[r][c] != ".":
                        values.append(board[r][c])
            if len(values) != len(set(values)):
                return False
    return True

def solve():
    for r in range(9):
        for c in range(9):
            if board[r][c] == ".":
                for digit in "123456789":
                    row_ok = digit not in board[r]
                    col_ok = all(board[x][c] != digit for x in range(9))
                    box_ok = True
                    for x in range((r // 3) * 3, (r // 3) * 3 + 3):
                        for y in range((c // 3) * 3, (c // 3) * 3 + 3):
                            if board[x][y] == digit:
                                box_ok = False
                    if row_ok and col_ok and box_ok:
                        board[r][c] = digit
                        if solve():
                            return True
                        board[r][c] = "."
                return False
    return True

if valid_board() and solve():
    print("Solved Sudoku:")
    for row in board:
        print(" ".join(row))
else:
    print("Invalid board or no solution exists")
