# Backtracking: choose a cell, explore a path, and undo a choice if it fails.
maze = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]
n = len(maze)
solution = [[0] * n for _ in range(n)]

def safe(row, col):
    return 0 <= row < n and 0 <= col < n and maze[row][col] == 1 and solution[row][col] == 0

def find_path(row, col):
    if row == n - 1 and col == n - 1:
        solution[row][col] = 1
        return True
    if safe(row, col):
        solution[row][col] = 1
        # Try down, right, up and left.
        if (find_path(row + 1, col) or find_path(row, col + 1)
                or find_path(row - 1, col) or find_path(row, col - 1)):
            return True
        solution[row][col] = 0  # Backtrack.
    return False

if maze[0][0] == 1 and maze[n - 1][n - 1] == 1 and find_path(0, 0):
    print("Solution path:")
    for row in solution:
        print(row)
else:
    print("No solution exists")
