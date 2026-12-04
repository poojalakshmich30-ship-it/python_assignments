# Find the number that appears only once.
nums = [4, 1, 2, 1, 2]
answer = 0
for number in nums:
    answer = answer ^ number  # Equal numbers cancel each other using XOR.
print("Single number:", answer)
