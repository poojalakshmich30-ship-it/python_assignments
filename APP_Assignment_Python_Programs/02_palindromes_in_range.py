# Print all palindrome numbers in a range.
m = int(input("Enter starting number: "))
n = int(input("Enter ending number: "))
palindromes = []
for number in range(m, n + 1):
    text = str(number)
    if text == text[::-1]:
        palindromes.append(number)
print("Palindrome numbers:", palindromes)
