# Count zero bits from the right until the first 1 bit.
number = int(input("Enter a positive integer: "))
count = 0
while number > 0 and number % 2 == 0:
    count += 1
    number = number // 2
print("Trailing binary zeros:", count)
