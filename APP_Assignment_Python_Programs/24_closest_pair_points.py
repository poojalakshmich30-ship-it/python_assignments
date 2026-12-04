# Compare every pair of points. This direct method is easy to understand.
import math
points = [(0, 0), (1, 1), (5, 5)]
minimum = float("inf")
for i in range(len(points)):
    for j in range(i + 1, len(points)):
        x1, y1 = points[i]
        x2, y2 = points[j]
        distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        minimum = min(minimum, distance)
print("Closest distance:", minimum)
