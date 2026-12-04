# NumPy example: validate an integer and insert it into an array.
# Install NumPy once with: python -m pip install numpy
import numpy as np

readings = np.array([10, 20, 30, 40, 50])
print("Original readings:", readings)
try:
    position = int(input("Enter insertion position (0 to 5): "))
    entered = input("Enter a whole-number reading: ")
    if not entered.isdigit():
        raise ValueError("Only positive whole-number digits are accepted")
    if position < 0 or position > len(readings):
        raise IndexError("Insertion position is outside the array")
    value = int(entered)
    readings = np.insert(readings, position, value)
    print("Updated readings:", readings)
except ValueError as error:
    print("Value error:", error)
except IndexError as error:
    print("Index error:", error)
finally:
    print("Sensor reading operation completed")
