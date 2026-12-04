# The expected sum is 0 + 1 + ... + n.
nums = [3, 0, 1]
n = len(nums)
expected_sum = n * (n + 1) // 2
actual_sum = sum(nums)
print("Missing number:", expected_sum - actual_sum)
