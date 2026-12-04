# Simple beginner approach: combine values, then sort them.
lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged = []
for one_list in lists:
    for value in one_list:
        merged.append(value)
merged.sort()
print("Merged sorted list:", merged)
