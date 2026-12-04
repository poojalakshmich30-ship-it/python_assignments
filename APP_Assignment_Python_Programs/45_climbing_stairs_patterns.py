# Count ways to climb n steps using 1-step or 2-step moves, and list the patterns.
def patterns(remaining, current):
    if remaining == 0:
        answers.append(current)
        return
    if remaining >= 1:
        patterns(remaining - 1, current + [1])
    if remaining >= 2:
        patterns(remaining - 2, current + [2])

n = int(input("Enter number of stairs: "))
answers = []
patterns(n, [])
print("Total ways:", len(answers))
print("Step patterns:")
for answer in answers:
    print(answer)
