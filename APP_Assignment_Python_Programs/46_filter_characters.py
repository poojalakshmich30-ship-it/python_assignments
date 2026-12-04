# Keep only the characters that satisfy the chosen condition.
text = input("Enter a string: ")
vowels = "aeiouAEIOU"
filtered = ""
for character in text:
    if character not in vowels:
        filtered += character
print("String after removing vowels:", filtered)
