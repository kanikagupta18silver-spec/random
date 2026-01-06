def sumDivisibleByK( nums: list[int], k: int) -> int:
    d = {}
    sum = 0
    for x in nums:
        if x in d:
            d[x] += 1
        else:
            d[x] = 1

    for x in d:
        if d[x] % k == 0:
            sum += x * d[x]
        
    return sum


print(sumDivisibleByK( [2, 2, 2, 2, 3, 3, 4, 11], 2 ))