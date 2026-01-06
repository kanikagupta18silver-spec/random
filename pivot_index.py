def pivot_index(nums):
    n = len(nums)
    from collections import deque

    right = deque([0])
    for i in range(-2, 0, -1):
        right.appendleft((nums[i-1] + right[0]))

    return list(right)

print(pivot_index([2, 3, 5, 6]))