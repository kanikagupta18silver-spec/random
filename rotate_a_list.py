def rotate(arr: list[int], k: int):
    from collections import deque
    q = deque(arr)
    for i in range(k):
        x = q.pop()
        q.appendleft(x)

    return list(q)

print(rotate([2, 3, 4, 5], 2))




    