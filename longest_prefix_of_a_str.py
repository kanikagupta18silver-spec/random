def longest_prefix(l: list[int]) -> str:
    l.sort()

    first = l[0]
    last = l[-1]
    common = []

    for i in range(len(first)):
        if first[i] == last[i]:
            common.append(first[i])
        else:
            break
    
    return ''.join(common)

print(longest_prefix(['abcde', 'abc']))