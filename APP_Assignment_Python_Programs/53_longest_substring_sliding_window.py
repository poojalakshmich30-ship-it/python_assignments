# Sliding window finds the longest substring without repeated characters.
text = input("Enter a string: ")
seen = set()
left = 0
maximum = 0
best_text = ""
for right in range(len(text)):
    while text[right] in seen:
        seen.remove(text[left])
        left += 1
    seen.add(text[right])
    current_length = right - left + 1
    if current_length > maximum:
        maximum = current_length
        best_text = text[left:right + 1]
print("Longest substring:", best_text)
print("Length:", maximum)
