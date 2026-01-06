def prefix_multiply(nums):
    prefix = [nums[0]]
    prev = prefix[-1]
    for i in range(1, len(nums)):
        prefix.append(prev * nums[i])
        prev = prefix[-1]

    postfix = [nums[-1]]
    previous = postfix[-1]
    for i in range(2, len(nums)+1):
        postfix.append(previous * nums[-i])
        previous = postfix[-1]

    postfix.reverse()

    return [postfix, prefix]

print(prefix_multiply([1, 2, 4, 6]))





        