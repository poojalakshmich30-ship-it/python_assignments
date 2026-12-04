# Decorator adds filtering to the original function.
def filter_values(function):
    def wrapper(values):
        result = function(values)
        return list(filter(lambda number: number <= 20, result))
    return wrapper

@filter_values
def get_values(values):
    return values

numbers = [5, 10, 25, 30, 15, 40, 20]
print("Filtered list:", get_values(numbers))
