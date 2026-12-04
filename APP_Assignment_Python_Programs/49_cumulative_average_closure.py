# The inner function remembers the numbers entered in earlier calls.
def make_average():
    numbers = []
    def add_number(value):
        numbers.append(value)
        average = sum(numbers) / len(numbers)
        print("Numbers:", numbers)
        print("Cumulative average:", average)
    return add_number

average = make_average()
average(10)
average(20)
average(30)
