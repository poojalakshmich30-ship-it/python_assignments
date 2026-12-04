# Calculate simple interest using metal and purity based rates.
def calculate_interest(metal, purity, amount, tenure):
    metal = metal.lower()
    rates = {
        "gold": {18: 8.0, 22: 7.5, 24: 7.0},
        "silver": {925: 10.0, 950: 9.5, 999: 9.0},
        "platinum": {900: 9.0, 950: 8.5, 999: 8.0}
    }
    if metal not in rates:
        raise ValueError("Unsupported metal")
    if purity not in rates[metal]:
        raise ValueError("Unsupported purity for this metal")
    rate = rates[metal][purity]
    return amount * rate * tenure / 100

try:
    # Example values. Change them to test other metals and purity levels.
    interest = calculate_interest("gold", 22, 500000, 2)
except TypeError as error:
    print("Missing argument:", error)
except ValueError as error:
    print("Invalid input:", error)
else:
    print("Interest amount:", interest)
finally:
    print("Loan calculation completed")
