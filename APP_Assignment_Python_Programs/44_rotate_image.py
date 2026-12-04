# Rotate a square matrix 90 degrees clockwise.
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(matrix)
# First transpose the matrix.
for r in range(n):
    for c in range(r + 1, n):
        matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
# Then reverse each row.
for row in matrix:
    row.reverse()
print("Rotated matrix:")
for row in matrix:
    print(row)
