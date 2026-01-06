def selection_sort(arr):
    n =len(arr)

    for i in range(n-1):
        min_index = i
        for j in range(i, n):

            if arr[j] < arr[min_index]:
                min_index = j
        
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

C = [-5, -24, -16, 0, 24, 34, 12, 45, 36, 78]
result = selection_sort(C)
print(result) 