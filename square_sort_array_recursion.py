
def sortedSquares( nums: list[int]) -> list[int]:

    
    for x in range(len(nums)):
        nums[x] = nums[x] ** 2
    
    def quick_sort(arr):
        n = len(arr) - 1
        left = []
        right = []
        pivot = arr[n:]

        if len(arr) <= 1:
            return  arr

        for i in range(n):
            if arr[i] <= pivot[0]:
                left.append(arr[i])
            else:
                right.append(arr[i])

        left = quick_sort(left)
        right = quick_sort(right)

        sorted_arr = left + pivot + right
        return sorted_arr

    result = quick_sort(nums)
    return result

# print(sortedSquares([16, 44, 7, 9]))