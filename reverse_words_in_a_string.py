def reverseWords(s: str) -> str:

    l = s.split(' ')
    d = []

    for i in range(len(l)):
        if l[i]:
            d.append(l[i])

    d.reverse()

    return ' '.join(d)

# print(reverseWords('hello   world'))