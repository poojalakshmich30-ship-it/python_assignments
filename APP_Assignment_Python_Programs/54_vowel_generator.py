# yield returns one vowel at a time instead of building a list.
def getvowels(name):
    vowels = "aeiouAEIOU"
    for character in name:
        if character in vowels:
            yield character

name = input("Enter your name: ")
print("Vowels:")
for vowel in getvowels(name):
    print(vowel)
