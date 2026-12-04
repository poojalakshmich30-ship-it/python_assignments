# Dynamic programming: minimum coins needed for each amount.
coins = [1, 2, 5]
amount = int(input("Enter amount: "))
dp = [float("inf")] * (amount + 1)
dp[0] = 0
for value in range(1, amount + 1):
    for coin in coins:
        if coin <= value:
            dp[value] = min(dp[value], dp[value - coin] + 1)
answer = dp[amount]
print("Minimum coins:", answer if answer != float("inf") else -1)
