# Find every way to split a string into dictionary words.
def segment(text, words, index=0):
    if index == len(text):
        return [""]
    answers = []
    for word in words:
        if text.startswith(word, index):
            for rest in segment(text, words, index + len(word)):
                answers.append(word + (" " + rest if rest else ""))
    return answers

text = "catsanddog"
dictionary = ["cat", "cats", "and", "sand", "dog"]
answers = segment(text, dictionary)
print("Can segment:", bool(answers))
print("Segmentations:")
print("\n".join(answers) if answers else "None")
