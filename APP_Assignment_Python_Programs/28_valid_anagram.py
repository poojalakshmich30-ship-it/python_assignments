# Two strings are anagrams when their sorted characters are equal.
first = input("Enter first word: ")
second = input("Enter second word: ")
print("Is anagram:", sorted(first) == sorted(second))
