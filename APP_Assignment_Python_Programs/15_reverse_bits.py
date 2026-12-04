# Reverse exactly 32 binary bits.
number = int(input("Enter a non-negative integer: "))
result = 0
for _ in range(32):
    last_bit = number & 1
    result = (result << 1) | last_bit
    number = number >> 1
print("Reversed bits as integer:", result)
