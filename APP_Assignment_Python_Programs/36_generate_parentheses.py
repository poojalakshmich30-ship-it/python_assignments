# Build only valid parentheses strings using backtracking.
def generate(n, current="", opened=0, closed=0):
    if len(current) == 2 * n:
        print(current)
        return
    if opened < n:
        generate(n, current + "(", opened + 1, closed)
    if closed < opened:
        generate(n, current + ")", opened, closed + 1)

n = int(input("Enter number of pairs: "))
generate(n)
