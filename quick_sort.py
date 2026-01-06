C = [3, 2, 1, 5, 4]

def quick_sort(arr):

    if len(arr) == 1 or len(arr) == 0:
        return arr

    n = len(arr) - 1
    pivot = arr[n:]
    left = []
    right = []
    for x in range(n):
        if arr[x] <= pivot[0]:
            left.append(arr[x])
        else:
            right.append(arr[x])

    left = quick_sort(left)
    right = quick_sort(right)

    sorted_arr = left + pivot + right
    return sorted_arr

print(quick_sort(C))





        