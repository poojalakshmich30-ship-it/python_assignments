# Print every palindromic substring. Repeated occurrences are counted separately.
text = input("Enter a lowercase string: ")
answers = []
for start in range(len(text)):
    for end in range(start + 1, len(text) + 1):
        part = text[start:end]
        if part == part[::-1]:
            answers.append(part)
print("Total count:", len(answers))
print("Palindromic substrings:")
for part in answers:
    print(part)
