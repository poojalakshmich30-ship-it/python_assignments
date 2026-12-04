# Add one to a number stored as a list of digits.
digits = [9, 9, 9]
for index in range(len(digits) - 1, -1, -1):
    if digits[index] < 9:
        digits[index] += 1
        break
    digits[index] = 0
else:
    digits.insert(0, 1)
print("After plus one:", digits)
