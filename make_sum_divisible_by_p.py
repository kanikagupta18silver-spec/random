def minSubarray( nums: list[int], p: int) -> int:
    n = len(nums)
    if sum(nums) % p == 0:
        return 0
    for i in range(n-1):
        l = i+1
        r = len(nums) // l
        low = 0
        high = l
        for i in range(r):  
            stk = list(nums)      
            del stk[low:high]
            if sum(stk) % p == 0:
                return l
            low += 1
            high += 1
    return -1

print(minSubarray([2,2,4,5], 9))
            
            
        