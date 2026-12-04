# Only values occurring exactly once are included in the sum.
numbers = [1, 3, 2, 3, 2, 4]
unique = []
for number in numbers:
    if numbers.count(number) == 1:
        unique.append(number)
print("Unique elements:", unique if unique else "None")
print("Sum:", sum(unique))
