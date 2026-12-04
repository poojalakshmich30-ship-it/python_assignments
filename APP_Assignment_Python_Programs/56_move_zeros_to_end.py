# Keep non-zero values in order, followed by all zeros.
numbers = [0, 1, 0, 3, 12, 0, 5]
non_zero = [number for number in numbers if number != 0]
zeros = [number for number in numbers if number == 0]
result = non_zero + zeros
print("Result:", result)
