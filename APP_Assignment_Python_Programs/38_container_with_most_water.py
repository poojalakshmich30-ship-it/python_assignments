# Two pointers: move the pointer at the shorter wall inward.
heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
left, right = 0, len(heights) - 1
best = 0
while left < right:
    width = right - left
    height = min(heights[left], heights[right])
    best = max(best, width * height)
    if heights[left] < heights[right]:
        left += 1
    else:
        right -= 1
print("Maximum water area:", best)
