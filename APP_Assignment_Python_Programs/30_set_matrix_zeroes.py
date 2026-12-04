# Remember which rows and columns contain zero before changing the matrix.
matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
zero_rows = set()
zero_columns = set()
for r in range(len(matrix)):
    for c in range(len(matrix[0])):
        if matrix[r][c] == 0:
            zero_rows.add(r)
            zero_columns.add(c)
for r in range(len(matrix)):
    for c in range(len(matrix[0])):
        if r in zero_rows or c in zero_columns:
            matrix[r][c] = 0
for row in matrix:
    print(row)
