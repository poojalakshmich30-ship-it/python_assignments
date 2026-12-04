# Track both maximum and minimum products because a negative can change the sign.
nums = [2, 3, -2, 4]
maximum = minimum = answer = nums[0]
for number in nums[1:]:
    if number < 0:
        maximum, minimum = minimum, maximum
    maximum = max(number, maximum * number)
    minimum = min(number, minimum * number)
    answer = max(answer, maximum)
print("Maximum product:", answer)
