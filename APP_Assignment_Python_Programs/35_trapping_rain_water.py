# For each position, water = smaller of left/right maximum minus its height.
heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
left_max = [0] * len(heights)
right_max = [0] * len(heights)
for i in range(len(heights)):
    left_max[i] = max(heights[:i + 1])
for i in range(len(heights)):
    right_max[i] = max(heights[i:])
water = 0
for i in range(len(heights)):
    water += min(left_max[i], right_max[i]) - heights[i]
print("Trapped water:", water)
