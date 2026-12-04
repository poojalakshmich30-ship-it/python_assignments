# XOR with 1 at bit position k flips that bit. This example uses 0-based indexing.
number = int(input("Enter number: "))
k = int(input("Enter bit position (0 is rightmost): "))
result = number ^ (1 << k)
print("After toggling:", result)
