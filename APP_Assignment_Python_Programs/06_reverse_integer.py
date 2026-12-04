# Reverse an integer and check the signed 32-bit range.
number = int(input("Enter an integer: "))
sign = -1 if number < 0 else 1
digits = str(abs(number))[::-1]
reversed_number = sign * int(digits)
if reversed_number < -(2 ** 31) or reversed_number > 2 ** 31 - 1:
    reversed_number = 0
print("Reversed integer:", reversed_number)
