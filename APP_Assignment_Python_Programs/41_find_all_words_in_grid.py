# Search each word by moving up, down, left or right without reusing a cell.
grid = [
    ["o", "a", "a", "n"],
    ["e", "t", "a", "e"],
    ["i", "h", "k", "r"],
    ["i", "f", "l", "v"]
]
words = ["oath", "pea", "eat", "rain"]
rows, cols = len(grid), len(grid[0])

def exists(word):
    def search(r, c, index):
        if index == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != word[index]:
            return False
        saved = grid[r][c]
        grid[r][c] = "#"  # Mark this cell as used in the current path.
        found = (search(r + 1, c, index + 1) or search(r - 1, c, index + 1)
                 or search(r, c + 1, index + 1) or search(r, c - 1, index + 1))
        grid[r][c] = saved
        return found
    for r in range(rows):
        for c in range(cols):
            if search(r, c, 0):
                return True
    return False

print("Words found:", [word for word in words if exists(word)])
