# Check whether usable triplets can form the target values.
triplets = [[2, 5, 3], [1, 8, 4], [1, 7, 5]]
target = [2, 7, 5]
found = [False, False, False]
for a, b, c in triplets:
    if a <= target[0] and b <= target[1] and c <= target[2]:
        if a == target[0]:
            found[0] = True
        if b == target[1]:
            found[1] = True
        if c == target[2]:
            found[2] = True
print("Can form target:", all(found))
