# A decorator checks whether the number passed to a function is a palindrome.
def palindrome_check(function):
    def wrapper(number):
        text = str(number)
        if text == text[::-1]:
            return "Palindrome"
        return "Not a palindrome"
    return wrapper

@palindrome_check
def check_number(number):
    return number

value = int(input("Enter a number: "))
print(check_number(value))
