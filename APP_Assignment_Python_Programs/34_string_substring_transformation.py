# Replace each character in the chosen substring by its previous alphabet letter.
text = "abcdef"
substring = "bcd"
start = text.find(substring)
if start == -1:
    print("Substring not found")
else:
    changed = ""
    for character in substring:
        if character == "a":
            changed += "z"
        else:
            changed += chr(ord(character) - 1)
    result = text[:start] + changed + text[start + len(substring):]
    print("Transformed string:", result)
