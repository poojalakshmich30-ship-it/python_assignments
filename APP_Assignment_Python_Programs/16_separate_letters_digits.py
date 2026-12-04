# Keep letters and digits in their original order.
text = input("Enter letters and digits: ")
letters = ""
digits = ""
for character in text:
    if character.isalpha():
        letters += character
    elif character.isdigit():
        digits += character
print([letters, digits])
