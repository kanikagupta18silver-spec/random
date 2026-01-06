def findXSum(nums: list[int], k: int, x: int) -> list[int]:

#     You are given an array nums of n integers and two integers k and x.

# The x-sum of an array is calculated by the following procedure:

# Count the occurrences of all elements in the array.
# Keep only the occurrences of the top x most frequent elements. If two elements have the same number of occurrences, the element with the bigger value is considered more frequent.
# Calculate the sum of the resulting array.
# Note that if an array has less than x distinct elements, its x-sum is the sum of the array.

# Return an integer array answer of length n - k + 1 where answer[i] is the x-sum of the subarray nums[i..i + k - 1].
    from collections import Counter
    n = len(nums)
    len_output = n - k + 1
    answer = [0] * len_output

    for i in range(len_output):
        arr = nums[i:i+k]
        sorted_arr = Counter(arr)
        if len(sorted_arr) < x:
            summ = sum(arr)
        else:
            sorted_arr = sorted(sorted_arr.items(), key= lambda p: (-p[1], -p[0]))
            summ = 0
            for y in range(x):
                summ += sorted_arr[y][0] * sorted_arr[y][1] 
        answer[i] = summ

    return answer

# print(findXSum([3,8,7,8,7,5], 2, 2))

    
