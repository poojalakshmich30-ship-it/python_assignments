# Find the cheapest order to multiply a chain of matrices.
# Dimensions [10, 30, 5, 60] means A1=10x30, A2=30x5, A3=5x60.
dimensions = [10, 30, 5, 60]
n = len(dimensions) - 1
dp = [[0] * n for _ in range(n)]
split = [[0] * n for _ in range(n)]
for length in range(2, n + 1):
    for i in range(n - length + 1):
        j = i + length - 1
        dp[i][j] = float("inf")
        for k in range(i, j):
            cost = dp[i][k] + dp[k + 1][j] + dimensions[i] * dimensions[k + 1] * dimensions[j + 1]
            if cost < dp[i][j]:
                dp[i][j] = cost
                split[i][j] = k
def show_order(i, j):
    if i == j:
        return "A" + str(i + 1)
    k = split[i][j]
    return "(" + show_order(i, k) + " x " + show_order(k + 1, j) + ")"
print("Minimum multiplication cost:", dp[0][n - 1])
print("Best order:", show_order(0, n - 1))
