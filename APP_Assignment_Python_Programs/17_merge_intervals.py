# Sort intervals and combine intervals that overlap.
intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
intervals.sort()
merged = []
for start, end in intervals:
    if not merged or start > merged[-1][1]:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)
print("Merged intervals:", merged)
