# Add the cube of every integer from a through b.
a, b = map(int, input("Enter a and b: ").split())
total = 0
for number in range(a, b + 1):
    total += number ** 3
print("Sum of cubes:", total)
