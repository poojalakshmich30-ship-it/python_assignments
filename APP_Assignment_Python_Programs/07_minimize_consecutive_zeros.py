# Generate binary strings with exactly K ones and find the smallest longest zero block.
from itertools import combinations

L, K = map(int, input("Enter L and K: ").split())
all_strings = []
best = L + 1
for positions in combinations(range(L), K):
    bits = ["0"] * L
    for position in positions:
        bits[position] = "1"
    value = "".join(bits)
    longest = max((len(part) for part in value.split("1")), default=0)
    all_strings.append((value, longest))
    best = min(best, longest)

print("Possible strings:")
for value, longest in all_strings:
    print(value, "-> max zeros =", longest)
print("Optimal arrangements:", [value for value, length in all_strings if length == best])
print("Minimum longest zero block:", best)
