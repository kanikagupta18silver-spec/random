def quick_sort(arr: list[int]):
    if not arr:
        return []
    n = len(arr)
    pivot = arr[-1]
    left = [x for x in arr[:n-1] if x <= arr[-1]]
    left = quick_sort(left)
    right = [x for x in arr[:n-1] if x > arr[-1]]
    right = quick_sort(right)
    listt = left + [pivot] + right
    return listt

print(quick_sort([2, 6, 7, 64, 24, 46]))
