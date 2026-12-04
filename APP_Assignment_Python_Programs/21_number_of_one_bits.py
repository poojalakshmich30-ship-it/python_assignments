# Count the number of 1s in the binary representation.
number = int(input("Enter a positive integer: "))
count = 0
while number > 0:
    if number % 2 == 1:
        count += 1
    number = number // 2
print("Number of set bits:", count)
