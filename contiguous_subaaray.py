def contiguous_subarray(arr: list[int]):
    l = 0
    r = len(arr) - 1
    maxx = 0
    while l < len(arr):
        while l <= r:
            list = arr[l:r+1]
            maxx = max(maxx, sum(list))
            r -= 1
        l += 1

    return maxx

print(contiguous_subarray([2, 4, 6, -4, -3, 4, 3]))
