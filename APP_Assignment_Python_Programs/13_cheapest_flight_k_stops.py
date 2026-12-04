# Bellman-Ford style update, limited to at most K+1 flights.
n = 4
flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
src, dst, k = 0, 3, 1
prices = [float("inf")] * n
prices[src] = 0
for _ in range(k + 1):
    previous = prices.copy()
    for start, end, cost in flights:
        if previous[start] != float("inf"):
            prices[end] = min(prices[end], previous[start] + cost)
print("Cheapest price:", prices[dst] if prices[dst] != float("inf") else -1)
