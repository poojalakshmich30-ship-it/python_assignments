# Three simple ways to calculate the sum of odd numbers.
numbers = [1, 2, 3, 4, 5, 6, 7]

def sum_odds(values):
    total = 0
    for value in values:
        if value % 2 != 0:
            total += value
    return total

# 1. Regular function parameter
print("Using function:", sum_odds(numbers))
# 2. List comprehension
odd_values = [value for value in numbers if value % 2 != 0]
print("Using list comprehension:", sum(odd_values))
# 3. User-defined function (same logic shown separately)
def add_odd_values(values):
    return sum([value for value in values if value % 2 != 0])
print("Using user-defined function:", add_odd_values(numbers))
