# Debugging example: use breakpoint() to inspect variables while running.
import random

guess = input("Predict heads or tails: ").lower()
toss = random.choice(["heads", "tails"])
result = toss

breakpoint()  # At the debugger, try: p guess, p toss, p result, n, c
if guess == result:
    print("Correct prediction!")
else:
    print("Wrong prediction. The toss was:", result)
