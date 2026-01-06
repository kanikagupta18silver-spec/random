def no_adjacency(f: list[int], n: int) -> list[bool]:

    if f[0] == 0 and f[1] == 0:
        f[0] = 1
        n -= 1

    for x  in range(1, len(f)-1):

        if f[x] == 0:
            if f[x-1] == 0 and f[x+1] == 0:
                f[x] = 1
                n -= 1

    if f[-2] == 0 and f[-1] == 0:
        f[-1] = 1

    return True if n == 0 else False