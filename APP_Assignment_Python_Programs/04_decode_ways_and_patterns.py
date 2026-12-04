# Count and display every valid decoding (1=A, ..., 26=Z).
def decode(text, index=0):
    if index == len(text):
        return [""]  # One complete decoding was found.
    if text[index] == "0":
        return []

    results = []
    one_digit = int(text[index])
    letter = chr(64 + one_digit)
    for rest in decode(text, index + 1):
        results.append(letter + rest)

    if index + 1 < len(text):
        two_digits = int(text[index:index + 2])
        if 10 <= two_digits <= 26:
            letter = chr(64 + two_digits)
            for rest in decode(text, index + 2):
                results.append(letter + rest)
    return results

number = input("Enter digit string: ")
answers = decode(number)
print("Total ways:", len(answers))
print("Decoded strings:")
if answers:
    for answer in answers:
        print(answer)
else:
    print("None")
