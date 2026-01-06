def insertion_sort(arr):

    n  = len(arr)

    for i in range(1, n):
        for j in range(i, 0, -1):

            if arr[j-1] > arr[j]:
                arr[j-1], arr[j] = arr[j], arr[j-1]
            else:
                break
    
    return arr

C = [-2, -5, -6, 0, 2, 3, 8, 7, 6, 9, 124, 67]
print(insertion_sort(C))

    